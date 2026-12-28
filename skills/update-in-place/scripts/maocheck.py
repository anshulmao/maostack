#!/usr/bin/env python3
"""maocheck: file checks shared by the Maostack skills.

Python 3.8+ standard library only. Reads files, never changes them.

  maocheck.py text   FILE                     print the text (docx, pptx, xlsx, md, txt)
  maocheck.py lint   FILE... [options]        dashes, leftover placeholders, banned phrases
  maocheck.py diff   OLD NEW                  wording added and removed between two versions
  maocheck.py book   FILE [--against OLD]     workbook health; with --against, what was lost
  maocheck.py skills DIR                      skills that mention files they do not contain
  maocheck.py privacy DIR [--terms FILE]      emails, local paths, keys, plus your own terms
  maocheck.py pack   ROOT OUTDIR              zip each skill, leaving out hidden and private files

Exit code: 0 clean, 1 problems found, 2 could not run.
"""
import argparse
import difflib
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
S = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
X14 = "{http://schemas.microsoft.com/office/spreadsheetml/2009/9/main}"
TEXT_TYPES = {".md", ".txt", ".csv", ".json", ".html", ".sql", ".py", ".js", ".yaml", ".yml"}


def fail(message):
    print(f"cannot run: {message}", file=sys.stderr)
    sys.exit(2)


def open_zip(path):
    try:
        return zipfile.ZipFile(path)
    except (OSError, zipfile.BadZipFile) as error:
        fail(f"{path}: {error}")


def number_in(name):
    found = re.search(r"(\d+)\.xml$", name)
    return int(found.group(1)) if found else 0


def runs(node, text_tag, break_tags):
    out = []
    for child in node.iter():
        if child.tag == text_tag:
            out.append(child.text or "")
        elif child.tag in break_tags:
            out.append(" ")
    return "".join(out)


def docx_blocks(node):
    """Paragraphs in reading order, with each table row joined into one line."""
    for child in node:
        if child.tag == W + "tr":
            cells = [" ".join(filter(None, (runs(p, W + "t", (W + "tab", W + "br")).strip()
                                            for p in cell.iter(W + "p"))))
                     for cell in child.iter(W + "tc")]
            yield "row", " | ".join(cells)
        elif child.tag == W + "p":
            yield "para", runs(child, W + "t", (W + "tab", W + "br")).strip()
        else:
            yield from docx_blocks(child)


def docx_lines(path):
    """(location, text) for the body, then headers, footers and notes."""
    with open_zip(path) as z:
        parts = [n for n in z.namelist()
                 if re.match(r"word/(document|header\d*|footer\d*|footnotes|endnotes)\.xml$", n)]
        for part in sorted(parts, key=lambda n: (n != "word/document.xml", n)):
            blocks = docx_blocks(ET.fromstring(z.read(part)))
            for i, (kind, text) in enumerate(blocks, 1):
                if text.strip(" |"):
                    yield f"{Path(part).stem} {kind} {i}", text


def pptx_lines(path):
    with open_zip(path) as z:
        parts = [n for n in z.namelist()
                 if re.match(r"ppt/(slides/slide|notesSlides/notesSlide)\d+\.xml$", n)]
        for part in sorted(parts, key=lambda n: ("notes" in n, number_in(n))):
            label = ("notes" if "notes" in part else "slide") + f" {number_in(part)}"
            for p in ET.fromstring(z.read(part)).iter(A + "p"):
                text = runs(p, A + "t", (A + "br",)).strip()
                if text:
                    yield label, text


class Book:
    """The parts of an xlsx that go missing or stale when tools rewrite it."""

    def __init__(self, path):
        self.sheets = {}
        with open_zip(path) as z:
            names = set(z.namelist())
            if "xl/workbook.xml" not in names:
                fail(f"{path} is not an xlsx workbook")
            shared = []
            if "xl/sharedStrings.xml" in names:
                for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(S + "si"):
                    # Skip phonetic runs, which are not part of the visible value.
                    direct = [t.text or "" for t in si.findall(S + "t")]
                    rich = [t.text or "" for r in si.findall(S + "r") for t in r.findall(S + "t")]
                    shared.append("".join(direct + rich))
            rels = {r.get("Id"): r.get("Target")
                    for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
            for sheet in ET.fromstring(z.read("xl/workbook.xml")).iter(S + "sheet"):
                target = rels[sheet.get(R + "id")].lstrip("/")
                part = target if target.startswith("xl/") else "xl/" + target
                raw = z.read(part)
                self.sheets[sheet.get("name")] = self.read_sheet(
                    raw, shared, sheet.get("state", "visible"))
            self.charts = sum(1 for n in names if re.match(r"xl/charts/chart\d+\.xml$", n))
            self.comments = sum(1 for n in names if re.match(r"xl/comments\d+\.xml$|xl/comments/", n))

    @staticmethod
    def read_sheet(raw, shared, state):
        root = ET.fromstring(raw)
        cells, results, uncached, errors = {}, {}, [], []
        formulas = 0
        for c in root.iter(S + "c"):
            ref, kind = c.get("r"), c.get("t")
            f, v = c.find(S + "f"), c.find(S + "v")
            value = v.text if v is not None else None
            if kind == "s" and value is not None:
                value = shared[int(value)]
            elif kind == "inlineStr":
                value = "".join(t.text or "" for t in c.iter(S + "t"))
            if f is not None:
                formulas += 1
                results[ref] = value
                if value is None and kind != "str":
                    uncached.append(ref)
            if kind == "e":
                errors.append(f"{ref} {value}")
            if value not in (None, "") or f is not None:
                cells[ref] = ("=" + f.text) if f is not None and f.text else value
        # Dropdowns live in two places: the standard list and Excel's x14 extension list.
        standard = sum(1 for _ in root.iter(S + "dataValidation"))
        extended = sum(1 for _ in root.iter(X14 + "dataValidation"))
        return {"state": state, "cells": cells, "results": results, "formulas": formulas, "uncached": uncached,
                "errors": errors, "validations": standard, "x14": extended}


def xlsx_lines(path):
    for name, sheet in Book(path).sheets.items():
        for ref, value in sheet["cells"].items():
            if value and not str(value).startswith("="):
                yield f"{name}!{ref}", str(value)


def lines_of(path):
    path = Path(path)
    if not path.is_file():
        fail(f"{path} not found")
    kind = path.suffix.lower()
    readers = {".docx": docx_lines, ".pptx": pptx_lines, ".xlsx": xlsx_lines, ".xlsm": xlsx_lines}
    if kind in readers:
        return list(readers[kind](path))
    if kind in TEXT_TYPES:
        body = path.read_text(encoding="utf-8", errors="replace").splitlines()
        return [(f"line {i}", t) for i, t in enumerate(body, 1) if t.strip()]
    fail(f"{path.name}: unsupported file type {kind or '(none)'}")


PLACEHOLDER = re.compile(
    r"\[(?:confirm|insert|your|name|date|link|tbc|tbd|xx|add|placeholder|client|company|amount)[^\]]*\]"
    r"|\blorem ipsum\b|\bTODO\b|\bTBD\b|\bXX+\b|\{\{[^}]*\}\}", re.I)


def clip(text, size=110):
    return text if len(text) <= size else text[:size - 3] + "..."


def cmd_text(args):
    for where, text in lines_of(args.file):
        print(f"{where}\t{text}")
    return 0


def cmd_lint(args):
    problems = 0
    for file in args.files:
        found = []
        for where, text in lines_of(file):
            if not args.allow_dashes and re.search("[\u2013\u2014]", text):
                found.append(("dash", where, text))
            if PLACEHOLDER.search(text):
                found.append(("placeholder", where, text))
            for phrase in args.ban or []:
                if phrase.lower() in text.lower():
                    found.append((f"banned '{phrase}'", where, text))
        print(f"{Path(file).name}: {len(found)} problem(s)")
        for kind, where, text in found[:args.max]:
            print(f"  {kind:<12} {where}: {clip(text)}")
        if len(found) > args.max:
            print(f"  ... {len(found) - args.max} more")
        problems += len(found)
    return 1 if problems else 0


def cmd_diff(args):
    old = [t for _, t in lines_of(args.old)]
    new = [t for _, t in lines_of(args.new)]
    added = removed = changed = 0
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        before, after = old[a1:a2], new[b1:b2]
        if op == "replace" and len(before) == len(after):
            changed += len(before)
            for x, y in zip(before, after):
                print(f"CHANGED\n  - {x}\n  + {y}")
            continue
        removed += len(before)
        added += len(after)
        for x in before:
            print(f"REMOVED\n  - {x}")
        for y in after:
            print(f"ADDED\n  + {y}")
    print(f"\n{changed} changed, {added} added, {removed} removed, "
          f"{len(old)} lines before, {len(new)} after")
    return 0


def cmd_book(args):
    book = Book(args.file)
    problems = []
    print(Path(args.file).name)
    for name, s in book.sheets.items():
        hidden = "" if s["state"] == "visible" else f" [{s['state']}]"
        print(f"  {name}{hidden}: {len(s['cells'])} cells, {s['formulas']} formulas, "
              f"{s['validations'] + s['x14']} dropdown rule(s)"
              + (f" ({s['x14']} in Excel's extension list)" if s["x14"] else ""))
        if s["uncached"]:
            problems.append(f"{name}: {len(s['uncached'])} formula(s) have no saved result and will "
                            f"show 0 or blank in previews, e.g. {', '.join(s['uncached'][:5])}. "
                            "Recalculate and save before delivering.")
        if s["errors"]:
            problems.append(f"{name}: error values {', '.join(s['errors'][:8])}")
        if s["x14"]:
            print(f"    note: openpyxl drops the {s['x14']} extension rule(s) on save; add them back.")
    if args.against:
        before = Book(args.against)
        print(f"compared with {Path(args.against).name}")
        for name in before.sheets.keys() - book.sheets.keys():
            problems.append(f"sheet '{name}' existed before and is gone")
        for name in book.sheets.keys() - before.sheets.keys():
            print(f"  new sheet: {name}")
        for name in (n for n in before.sheets if n in book.sheets):
            b, n = before.sheets[name], book.sheets[name]
            keys = b["cells"].keys() | n["cells"].keys()
            moved = sorted(k for k in keys if b["cells"].get(k) != n["cells"].get(k))
            if moved:
                print(f"  {name}: {len(moved)} cell(s) differ")
                for k in moved[:args.max]:
                    print(f"    {k}: {clip(str(b['cells'].get(k)), 50)} => {clip(str(n['cells'].get(k)), 50)}")
                if len(moved) > args.max:
                    print(f"    ... {len(moved) - args.max} more")
            results = [k for k in n["results"] if k in b["results"] and b["results"][k] != n["results"][k]]
            if results:
                print(f"  {name}: {len(results)} formula result(s) differ")
                for k in results[:args.max]:
                    print(f"    {k}: {b['results'][k]} => {n['results'][k]}")
                if len(results) > args.max:
                    print(f"    ... {len(results) - args.max} more")
            rules_before, rules_now = b["validations"] + b["x14"], n["validations"] + n["x14"]
            if rules_now < rules_before:
                problems.append(f"{name}: dropdown rules fell from {rules_before} to {rules_now}")
        for label in ("charts", "comments"):
            if getattr(book, label) < getattr(before, label):
                problems.append(f"{label} fell from {getattr(before, label)} to {getattr(book, label)}")
    for p in problems:
        print(f"PROBLEM {p}")
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


# Only paths in the folders a skill bundles; other paths in prose are usually the user's own files.
BUNDLED = re.compile(r"(?<![\w/.\\-])((?:references?|scripts|assets|templates)/[\w./-]+\.\w{1,5})\b")


def cmd_skills(args):
    broken = total = 0
    for skill_file in sorted(Path(args.dir).glob("**/SKILL.md")):
        total += 1
        folder = skill_file.parent
        body = skill_file.read_text(encoding="utf-8", errors="replace")
        missing = sorted({m for m in BUNDLED.findall(body) if not (folder / m).exists()})
        head = re.match(r"---\s*\n(.*?)\n---", body, re.S)
        notes = [] if head and "name:" in head.group(1) and "description:" in head.group(1) \
            else ["front matter needs name and description"]
        if missing:
            notes.append(f"missing {', '.join(missing)}")
        if notes:
            broken += 1
            print(f"{folder.name}: {'; '.join(notes)}")
    print(f"{total} skill(s) checked, {broken} with problems")
    return 1 if broken else 0


PRIVATE = {
    "email": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]*[a-z]{2,}\b", re.I),
    "local path": re.compile(r"\b[A-Z]:\\\w|/Users/\w|/home/\w|/mnt/\w|/root/"),
    "key or token": re.compile(
        r"\b(?:sk|pk|ghp|gho|xox[bap]|AKIA)[-_A-Za-z0-9]{16,}\b|-----BEGIN [A-Z ]*PRIVATE KEY"
        r"|\b(?:password|secret|token|api[_-]?key)\s*[=:]\s*['\"]?[\w-]{8,}", re.I),
    "web link": re.compile(r"https?://\S+"),
    "money": re.compile(r"\b(?:RM|MYR|USD|SGD)\s?\d[\d,.]*"),
}


def cmd_privacy(args):
    terms = []
    if args.terms:
        terms = [t.strip() for t in Path(args.terms).read_text(encoding="utf-8").splitlines() if t.strip()]
    hits = files = 0
    me = Path(__file__).resolve()
    for path in sorted(Path(args.dir).rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_TYPES | {".docx", ".pptx", ".xlsx"}:
            continue
        if path.name == me.name:  # its own patterns would match
            continue
        files += 1
        for where, text in lines_of(path):
            found = [k for k, rx in PRIVATE.items() if rx.search(text)]
            found += [f"term '{t}'" for t in terms if re.search(rf"\b{re.escape(t)}\b", text, re.I)]
            for kind in found:
                hits += 1
                print(f"{path.relative_to(args.dir)} {where} [{kind}] {clip(text)}")
    print(f"{files} file(s) scanned, {hits} hit(s)")
    return 1 if hits else 0


PACKED_FOLDERS = {"agents", "assets", "reference", "references", "scripts", "templates"}
PRIVATE_TYPES = {".pem", ".key", ".p12", ".pfx", ".log", ".sqlite", ".sqlite3", ".db", ".pyc"}


def packable(path):
    """Only SKILL.md, a licence and the known folders ship; hidden, linked and private files never do."""
    if any(part.startswith((".", "__")) for part in path.parts) or path.suffix.lower() in PRIVATE_TYPES:
        return False
    return path.parts[0] in PACKED_FOLDERS if len(path.parts) > 1 else path.stem in ("SKILL", "LICENSE", "NOTICE")


def cmd_pack(args):
    root, out = Path(args.root).resolve(), Path(args.outdir).resolve()
    skills = sorted((root / "skills").glob("*/SKILL.md"))
    if not skills:
        fail(f"no skills/*/SKILL.md under {root}")
    if out == root or root in out.parents:
        fail("OUTDIR must be outside ROOT, or the zips would end up in the stack")
    out.mkdir(parents=True, exist_ok=True)
    shared = root / "scripts" / "maocheck.py"
    for skill in skills:
        folder = skill.parent
        files = {f.relative_to(folder): f for f in folder.rglob("*") if f.is_file() and not f.is_symlink()}
        skipped = sorted(str(n) for n in files if not packable(n))
        # The script has one source; each skill that uses it gets the current copy.
        if "scripts/maocheck.py" in skill.read_text(encoding="utf-8"):
            files[Path("scripts/maocheck.py")] = shared
        with zipfile.ZipFile(out / f"{folder.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for name in sorted(n for n in files if packable(n)):
                z.write(files[name], Path(folder.name) / name)
        print(f"{folder.name}.zip" + (f" (left out {', '.join(skipped)})" if skipped else ""))
    return 0


def main():
    if hasattr(sys.stdout, "reconfigure"):  # Windows consoles default to a narrow code page
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("text"); p.add_argument("file"); p.set_defaults(run=cmd_text)
    p = sub.add_parser("lint"); p.add_argument("files", nargs="+")
    p.add_argument("--allow-dashes", action="store_true")
    p.add_argument("--ban", action="append", metavar="PHRASE")
    p.add_argument("--max", type=int, default=20); p.set_defaults(run=cmd_lint)
    p = sub.add_parser("diff"); p.add_argument("old"); p.add_argument("new"); p.set_defaults(run=cmd_diff)
    p = sub.add_parser("book"); p.add_argument("file"); p.add_argument("--against", metavar="OLD")
    p.add_argument("--max", type=int, default=15); p.set_defaults(run=cmd_book)
    p = sub.add_parser("skills"); p.add_argument("dir"); p.set_defaults(run=cmd_skills)
    p = sub.add_parser("privacy"); p.add_argument("dir"); p.add_argument("--terms", metavar="FILE")
    p.set_defaults(run=cmd_privacy)
    p = sub.add_parser("pack"); p.add_argument("root"); p.add_argument("outdir"); p.set_defaults(run=cmd_pack)
    args = parser.parse_args()
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
