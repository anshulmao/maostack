"""Tests for maocheck.py. Run: python3 -m unittest discover scripts"""
import contextlib
import io
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import maocheck  # noqa: E402

MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
X14 = "http://schemas.microsoft.com/office/spreadsheetml/2009/9/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WORD = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def workbook(path, sheets):
    names = list(sheets)
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("xl/workbook.xml", f'<workbook xmlns="{MAIN}" xmlns:r="{REL}"><sheets>' + "".join(
            f'<sheet name="{n}" sheetId="{i}" r:id="r{i}"/>' for i, n in enumerate(names)) + "</sheets></workbook>")
        z.writestr("xl/_rels/workbook.xml.rels", "<Relationships>" + "".join(
            f'<Relationship Id="r{i}" Target="worksheets/sheet{i}.xml"/>' for i in range(len(names)))
            + "</Relationships>")
        for i, n in enumerate(names):
            z.writestr(f"xl/worksheets/sheet{i}.xml",
                       f'<worksheet xmlns="{MAIN}" xmlns:x14="{X14}"><sheetData><row>{sheets[n]}</row></sheetData>'
                       + ("<x14:dataValidation/>" if n == "Rules" else "") + "</worksheet>")


def document(path, *paragraphs):
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("word/document.xml", f'<w:document xmlns:w="{WORD}"><w:body>' + "".join(
            f"<w:p><w:r><w:t>{p}</w:t></w:r></w:p>" for p in paragraphs) + "</w:body></w:document>")


def run(*argv):
    out, old = io.StringIO(), sys.argv
    sys.argv = ["maocheck.py", *map(str, argv)]
    try:
        with contextlib.redirect_stdout(out):
            code = maocheck.main()
    finally:
        sys.argv = old
    return code, out.getvalue()


class Checks(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)

    def test_formula_without_result_is_a_problem(self):
        workbook(self.dir / "a.xlsx", {"One": '<c r="A1"><f>1+1</f></c>'})
        workbook(self.dir / "b.xlsx", {"One": '<c r="A1"><f>1+1</f><v>2</v></c>'})
        self.assertEqual(run("book", self.dir / "a.xlsx")[0], 1)
        self.assertEqual(run("book", self.dir / "b.xlsx")[0], 0)

    def test_lost_sheet_and_lost_extension_dropdown(self):
        cell = '<c r="A1"><v>1</v></c>'
        workbook(self.dir / "old.xlsx", {"Notes": cell, "Rules": cell})
        workbook(self.dir / "new.xlsx", {"Rules": cell})
        code, out = run("book", self.dir / "new.xlsx", "--against", self.dir / "old.xlsx")
        self.assertEqual(code, 1)
        self.assertIn("sheet 'Notes' existed before and is gone", out)
        with zipfile.ZipFile(self.dir / "new.xlsx") as z:
            parts = {n: z.read(n).replace(b"<x14:dataValidation/>", b"") for n in z.namelist()}
        with zipfile.ZipFile(self.dir / "bare.xlsx", "w") as z:
            for name, body in parts.items():
                z.writestr(name, body)
        self.assertIn("dropdown rules fell from 1 to 0",
                      run("book", self.dir / "bare.xlsx", "--against", self.dir / "new.xlsx")[1])

    def test_changed_formula_results_are_listed(self):
        for name, value in (("old", 2), ("new", 3)):
            workbook(self.dir / f"{name}.xlsx",
                     {"One": f'<c r="A1"><v>{value - 1}</v></c><c r="A2"><f>A1+1</f><v>{value}</v></c>'})
        out = run("book", self.dir / "new.xlsx", "--against", self.dir / "old.xlsx")[1]
        self.assertIn("1 formula result(s) differ", out)
        self.assertIn("A2: 2 => 3", out)

    def test_lint_and_diff(self):
        document(self.dir / "a.docx", "Fee is 100", "Notice: 7 days")
        document(self.dir / "b.docx", "Fee is 120", "Notice: 7 days", "Aug\u2013Sep [Confirm date]")
        self.assertEqual(run("lint", self.dir / "a.docx")[0], 0)
        code, out = run("lint", self.dir / "b.docx")
        self.assertEqual((code, "dash" in out, "placeholder" in out), (1, True, True))
        out = run("diff", self.dir / "a.docx", self.dir / "b.docx")[1]
        self.assertIn("+ Fee is 120", out)
        self.assertNotIn("Notice", out)

    def test_dropdowns_are_counted_whatever_the_prefix(self):
        for tag, space in (("s:dataValidation", f'xmlns:s="{MAIN}"'), ("q:dataValidation", f'xmlns:q="{X14}"')):
            for name, rule in (("old", f"<{tag} {space}/>"), ("new", "")):
                workbook(self.dir / f"{name}.xlsx", {"One": f'<c r="A1"><v>1</v></c>{rule}'})
            code, out = run("book", self.dir / "new.xlsx", "--against", self.dir / "old.xlsx")
            self.assertEqual(code, 1, tag)
            self.assertIn("dropdown rules fell from 1 to 0", out)

    def test_pack_leaves_out_private_files(self):
        root = self.dir / "stack"
        names = [".env", ".git/config", "scripts/maocheck.py", "skills/demo/.env", "skills/demo/notes.txt",
                 "skills/demo/assets/a.svg", "skills/demo/assets/site.key", "skills/demo/scripts/.env.local"]
        for name in names:
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text("x")
        (root / "skills/demo/SKILL.md").write_text("Run scripts/maocheck.py")
        run("pack", root, self.dir / "out")
        self.assertEqual([f.name for f in (self.dir / "out").iterdir()], ["demo.zip"])
        with zipfile.ZipFile(self.dir / "out" / "demo.zip") as z:
            self.assertEqual(sorted(z.namelist()),
                             ["demo/SKILL.md", "demo/assets/a.svg", "demo/scripts/maocheck.py"])

    def test_skills_and_privacy(self):
        skill = self.dir / "s" / "demo"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("---\nname: demo\ndescription: x\n---\nRun scripts/gone.py\n")
        self.assertIn("missing scripts/gone.py", run("skills", self.dir / "s")[1])
        (skill / "note.md").write_text("write to someone@example.com\n")
        self.assertEqual(run("privacy", self.dir / "s")[0], 1)

    def test_skill_copies_match_the_source(self):
        root = Path(__file__).resolve().parents[1]
        copies = sorted(root.glob("skills/*/scripts/maocheck.py"))
        self.assertTrue(copies)
        for copy in copies:
            self.assertEqual(copy.read_bytes(), (root / "scripts" / "maocheck.py").read_bytes(), copy)


if __name__ == "__main__":
    unittest.main()
