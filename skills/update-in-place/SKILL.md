---
name: update-in-place
description: Update a live spreadsheet or tracker someone is already using, in the same file, without losing their edits, sheets, dropdowns or formula results. Use for "update my tracker" or "make these changes to my file".
---

# Update a live workbook in place

Use this when a workbook is in use and has to stay the same file: "update the tracker with these invoices", "make these changes to my actual file", "don't overwrite, just update it". Not for building a new workbook or one-off analysis.

The owner keeps working in this file while you do. Assume it has moved on since you last saw it.

## What you need

The live file's location and the new information. If they say "don't change anything yet", stop after step 2 and give them the findings.

## 1. Take a fresh copy and look

Copy the live file now, even if you have one from earlier, and keep that copy as BEFORE in a scratch folder, not beside the original. Note its modified time. Then run `python3 scripts/maocheck.py book BEFORE` from this skill's folder. If the script is not installed, list every sheet including hidden ones, the formula and dropdown counts, and any errors.

If you hold an older copy, compare them. New sheets, notes and changed values are the owner's work.

## 2. Work out the change

Match each incoming item to a row using a stable key such as an invoice number, not a name. List what will be added, moved, changed and left alone. Check amounts against the source document, including whether tax is in or out.

Go ahead when the mapping is clear. If an amount is not written down but the workbook lets you work it out, for example one of several instalments of a stated total, use it, mark it CONFIRM in the workbook and say so first in your reply. Ask, as one short numbered list, when an item matches two rows, matches none, or conflicts with a value already there.

Unknown is "TBC", never 0. An item that moves stage leaves its old place, unless the workbook is designed to be cumulative. When only part of a row moves, split the amount: the paid part moves, the rest stays, and the two still add up to the original. Check that the dates on both rows still fit.

## 3. Edit

Follow the workbook's own structure, formats and formulas. Extend formulas and totals to new rows. Do not restyle, reorder or rename anything you were not asked to. If there is a changelog sheet, add a line. If there is none, suggest one instead of adding it.

## 4. Recalculate and check

Most code libraries save formulas without their results, so the dashboard shows 0 in previews. Some engines keep old saved results instead of recalculating them, so clear the saved results first (an openpyxl save does this). Then recalculate, for example `soffice --headless --convert-to xlsx --outdir OUT FILE`, then run:

`python3 scripts/maocheck.py book AFTER --against BEFORE`

The check covers values, sheets, dropdowns, charts and comments, not formatting, so look at the changed sheets as well. It must report no missing sheets, no lost dropdowns, no errors and no formulas without results. Read the list of changed cells: each one should be yours. Then read the list of changed formula results. Work out the new totals yourself first, and check that they appear there: a clean check with unmoved totals means the file was not recalculated. Check that the dashboard total equals the sum of the sheets under it. If the conversion changed formatting or charts, open the original and carry across only the changed values, together with the new formula results.

## 5. Put it back

Check the live file's modified time once more. If it changed, start again from the new copy. If the file is open or locked, ask them to close it. Do not leave a second file beside it unless they ask.

Report the rows you changed, the totals before and after, and anything still TBC. Do not list the cells you left alone.

## Done when

- Same path and file name, every original sheet present.
- The check passes with BEFORE as the baseline.
- Totals agree with the source documents.
- The owner can read the change in under a minute.

## What has gone wrong before

- The dashboard showed 0 everywhere, because formula results had not been saved.
- A sheet of the owner's notes disappeared, because an older copy was edited and saved over the live one.
- A recalculated file passed every check with last week's totals still saved in it.
- Dropdowns vanished. Excel can store them in an extension list that openpyxl drops on save. Add them back.
- The same project was counted in two stages.
