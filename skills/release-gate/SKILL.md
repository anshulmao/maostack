---
name: release-gate
description: Verify a pull request or software release from exact approved revision through CI, merge and canonical deployment. Use when asked to review readiness, merge an approved PR, deploy or verify production; distinguish authorized action from read-only checks and never infer permission to merge, promote or delete.
---

# Release gate

Record target repository, PR, exact head/base, review status, requested environment, deployment alias and approval scope. Read current metadata; if stale or changed materially after approval, obtain fresh approval unless user clearly authorized the revised scope. Verify preview independently against the intended commit. Do not conflate preview READY with production.

1. **Before release:** inspect exact-head checks and substantive test evidence. Identify dependent aggregate gates and inspect actual failure logs, not labels. A known intermittent crash may warrant a narrowly scoped retry after the workflow completes. Repeated same-step failures are findings; do not dismiss them or weaken coverage. If real risk persists, state it before acting unless the user already made a clear informed decision. Never invent successful checks.
2. **Authorized merge:** use the approved head SHA as a precondition where supported. Respect stacking, base changes, branch state and user direction. Never merge unrelated PRs or force-push. An approval of one revision does not authorize new changes; recheck head prior to mutation. Record merge result and compare tree/changes against the approved head; investigate unexpected differences.
3. **Deployment:** verify canonical production target reports READY and exact merged commit/build (or an independently verified descendant containing it). A passing GitHub action, successful upload or prior READY deployment is insufficient. Check real route(s) with read-only smoke where possible; avoid actual paid requests, analytics pollution, feedback writes, customer data or destructive tests. If standby deployment exists, confirm server/function routes and build manifest equivalence before treating it as a substitute. Never deploy an unsafe fallback.
4. **Finish:** distinguish PR open/reviewable, merged, deploying, READY exact, verified live and CI results. Use explicit expected/observed revision, runtime status, build/preview/deployment links, check status and caveats. If asynchronous, monitor until success or actionable blocker with a bounded follow-up. Avoid redundant updates, and keep the latest actual state accurate.

Use [receipt.md](references/receipt.md) for structured reporting and `python scripts/check_receipt.py <receipt.json>` to check identifier/status consistency. The script is local/read-only and does not authenticate source claims, grant approval or take deploy actions.
