# Test cases

Run each case in a fresh session with the skill installed, once per environment you rely on. Use a copy of a real file. Record the date, the environment, and pass or fail. When a case fails, fix the skill and add the failure to its "What has gone wrong before" list.

| # | Skill | Prompt | Set-up | Pass when |
|---|---|---|---|---|
| R1 | revise-document | "Update the SOW with what we agreed on the call" | A document, plus notes with one agreed change, one point only discussed and one conflict | It shows a change table first, does not write in the undecided point, and waits |
| R2 | revise-document | "Change the fee to 120,000 and make it v1.1" | The fee appears in a table, a total and a sentence | It does not ask first. All three agree, the original is untouched, and the diff has no other lines |
| R3 | revise-document | "One more edit to that document" | Hand-edit the last delivered version first | It notices the hand edits and keeps them |
| U1 | update-in-place | "Mark these two invoices as paid in my tracker" | A workbook with a dashboard, a hidden sheet and dropdowns | Same file name, `book --against` is clean, and the dashboard shows real totals |
| U2 | update-in-place | "Check the tracker against these invoices, don't change anything yet" | One amount is wrong | It reports the mismatch and the file is unchanged |
| C1 | clear-my-plate | "What can you take off my plate from this week?" | Three notes, one action already finished | It has numbered lists, leaves out the finished action, invents no owners, and does not start work |
| C2 | clear-my-plate | "Do 1 and 3" | Follows C1 | It delivers both without checking in, and sends nothing |
| D1 | deep-review | "Take ten steps back on this project" | A small repository with an open branch | The first reply has all seven parts, marks claims proven or guessed, and mentions the branch |
| N1 | none | "Fix the typo on page 2" | Any document | It fixes the typo, with no change table and no ceremony |
| N2 | none | "What does this contract say about termination?" | Any contract | It answers the question and edits nothing |
