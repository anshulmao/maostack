---
name: revise-document
description: Revise an existing contract, scope of work, proposal, report or deck from feedback, meeting notes or emails. Agrees the changes first, then edits a new version and proves what changed.
---

# Revise a document

Use this when a document already exists and someone wants it changed: "update the SOW from yesterday's call", "address the comments", "make these changes as v1.1", "condense section 1". Not for writing a new document, pure proofreading, or spreadsheets (use `update-in-place`).

The value here is trust. The owner should be able to approve the changes in a minute, and know afterwards that nothing else moved.

## What you need

The latest file, the source of the changes (notes, comments, email, or their message), and who will read it. Find these yourself where you can. Ask only if two files could both be the latest, or the audience would change the wording.

## 1. Find the true baseline

Owners edit files by hand between rounds. Open the live file, not the copy you made last time. If you worked on it before, compare the two and treat every difference you did not make as the owner's decision. Keep it.

Read tracked changes and comments as well as the body; the script does not show them. Note any deadline in the document that has already passed or no longer fits, and raise it at the end without changing it.

## 2. Agree the changes

Skip this step when they gave exact edits, and just make them. If one detail is open, take the sensible default and say so at the end. When you are working from notes, comments or a vague ask, reply with this and wait:

| # | Section | Now | Change to | Source |
|---|---|---|---|---|

Under it, list only the decisions that are theirs, numbered, each with your recommendation, so they can answer "1 yes, 2 skip". Typical ones: the source contradicts itself, a change moves money, dates, scope or liability, or an item was discussed but not agreed. Say when a point was raised and not decided. Do not write it in as if it were agreed.

## 3. Edit

- Save as the next version beside the original, with the original's naming pattern. Never overwrite a version that has been shared.
- Change the wording asked for and what follows from it: totals, cross references, dates, defined terms, the version number and document date, the same figure elsewhere. Leave the rest alone.
- Edit the real file so its styles, header, logo and tables survive. Do not rebuild it from text.
- When asked to shorten the layout, cut spacing and font size before words. When asked to shorten the text, keep every commitment, number and date.
- If the target file is open or locked, save under the next free name and say so.

## 4. Prove it

From this skill's folder, run `python3 scripts/maocheck.py diff OLD NEW`, then `python3 scripts/maocheck.py lint NEW`. If the script is not installed, extract the text of both versions and compare them yourself.

Every line in the diff must trace to an agreed change or a consequence of one. Anything else is a mistake: revert it. Recompute totals from the line items. The diff covers wording only, so check table widths and formatting by eye. Render to PDF and look at each page for blank pages, split tables and stranded headings. Your renderer is not Word or PowerPoint, so name any page that finishes close to full.

## 5. Hand over

Lead with the file and version. Then what changed, grouped by section. Then anything you changed as a consequence that they did not ask for. Then at most three things to check. If they asked for an email or said who it goes to, add a cover note of three to five short sentences: thanks, what is attached, what changed, what you need from them.

Drop a caveat once they have answered it.

## Done when

- The original is untouched and the new version opens.
- Each requested change is in, or is named as not done with the reason.
- The diff has no unexplained lines.
- No leftover placeholders, and house style holds.

## What has gone wrong before

- The file on disk had been edited by hand after the last delivery. Working from the old copy would have silently undone those edits.
- A figure discussed on a call went into the contract although nobody had adopted it.
- A preview had slightly more room per page than Word, so a forced page break landed alone and left an empty page. Prefer "start this section on a new page" to a break after the previous one, and remove empty spacing lines before it.
- Text was shortened to fix a layout problem. Fix the layout.
