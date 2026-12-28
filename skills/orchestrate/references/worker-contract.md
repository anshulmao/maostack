# Worker contract

## Brief
- Goal and exact scope; what stays unchanged.
- Current authoritative revision/artifact/environment and input locations (only those authorized).
- Independent lane and writable ownership; dependencies and shared immutable inputs.
- No side effects beyond user authorization. For audits use local/synthetic fixtures; avoid live data writes, paid calls, real metrics pollution or secret exposure.
- Tests and definition of done, anticipated edge cases, requested screenshot/log/source evidence and limits.
- Expected return: summary, files/changes and exact refs, executed cases with expected/observed results, evidence, blockers and caveats. Notify coordinator on material findings, not on every tool call.

## Integrator checklist
- Reconfirm base plus supplied input provenance before integrating.
- Deduplicate findings without losing corroboration; reconcile conflicts with targeted controls.
- Distinguish implementation, build, review, deployment and production verification.
- One final deliverable and handoff, including unverified scope, known residual risk and required decisions.
- If external action awaits authorization, complete unaffected preparation; don't invent permission.
