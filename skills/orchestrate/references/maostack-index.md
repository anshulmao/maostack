# Maostack routing guide

Use skills when present; never assume a plugin, model or fresh device can read them. Existing skills retain their own instructions and permissions. Use these workflows only where relevant.

| Workflow | Route | Output |
|---|---|---|
| Complex task delegation or fixing an audit | orchestrate | Verified task ledger, integrated result |
| Broad software test at a checkpoint | checkpoint-audit | Ranked findings and validated JSON ledger |
| Approved PR/release verification | release-gate (or workflow recipe) | Exact approved head, CI, merge, production receipt |
| Visual design from references | extract-taste + ui-ux-pro-max + Capture when available | Design spec / tested preview |
| Spoken brain dump to written draft | anshul-writing-voice | Voice-preserving draft and revisions |
| Career-target company research | career-company-research | Verified company/role brief |
| Changes to an existing contract, report, proposal or deck | revise-document | New version plus a diff of what moved |
| Changes to a spreadsheet or tracker in use | update-in-place | Same file, checked against the earlier copy |
| Catch-up, open actions, "what can you take off me" | clear-my-plate | Numbered offers, then finished outputs |
| Step back on a whole product, codebase or plan | deep-review (checkpoint-audit for a software audit at one revision) | Ranked questions and a simplification plan |
| Website copy parity | copy-sync recipe | Stable content inventory, approved diff, parity tests |
| Trace/evaluation design | trace-to-eval recipe | De-identified scenario matrix, judge rubric, fixtures |
| Prototype exploration | prototype-lab recipe | Scoped tested flow, private preview, limits |
| Job application packet | career-packet recipe + existing research/writing/drafting skills | Eligibility, evidence, tailored materials |
| Reading, learning, interview, habit review | narrow recipes/templates | Checked artifact, rubric or review |
| Weekly research, roles, email and portfolio analytics | reuse existing scheduled tasks and relevant connector skills | Evidence, changes, actions; no duplicate schedules |

Prefer connector integrations for their own supported actions: GitHub/Vercel for releases; PostHog/Supabase/Data for privacy-preserving analytics; Browser/Capture/Figma/Canva for visual evidence and design; Drive/Gmail/Calendar/Granola/Todoist/Notion/Pages for personal workflows. Verify current connections and approvals before side effects. Do not hardcode account identifiers.

The strongest additional standalone skill candidates are copy-sync, trace-to-eval, career-application-packet and prototype-lab. Start with the recipes, promote into independent skills after real forward tests demonstrate repeatable value. Habit-export review, PDF packs and calendar imports benefit from deterministic local utilities with dry runs.
