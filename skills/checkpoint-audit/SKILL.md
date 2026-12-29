---
name: checkpoint-audit
description: Coordinate a read-only checkpoint audit of a shipped app or proposed release, with pinned revision, complementary code and real-user-path coverage, reproducible findings, and an actionable handoff. Use for an explicit audit, broad QA pass, or release readiness review; not for a routine code edit or automatic permission to fix, merge, or deploy.
---

# Checkpoint audit

## 1. Set the checkpoint before testing

Record goal, authorized scope, working environment, repo/ref, **exact commit and tree** (or immutable deployment/build ID), public entry points, and exclusions. Verify the live alias separately if it matters; never infer a deployment from a Git push. A dirty or stale checkout is a source of dependencies, not evidence. Use a fresh read-only/isolated checkout; inspect lockfile equality before borrowing dependencies. Prefer a same-commit CI build with checksum when a clean local build is slow. Mark source vs exact artifact vs older baseline in every result. Do not alter another worker’s files or file permissions.

Audit means inspect/test/report, not change production. Test on loopback or intercepted hosts using synthetic data. Block all unnecessary external requests and mock collectors/writes/paid APIs. Use only disallowed-network/read-only test modes that preserve realistic semantics; label what mocks cannot validate. If a measurement or action requires consent, pause that action and continue safe coverage.

## 2. Divide by surface; keep one ledger

If independent work and delegation are authorized, one coordinator owns integration/release/coverage and delegates non-overlapping surface lanes, each with a committed baseline, clear access/safety constraints, and an evidence folder. A common verified artifact can be read-only to all workers; each uses separate browser temp files, ports and work outputs. Do not require a particular model, device, or tool if unavailable. Confirm a usable local browser/toolchain early; if blocked, separate exact CI evidence and static findings from unexecuted user paths.

Federate cases with `ID | surface/entry | setup and case | expected | observed | environment | status | evidence`. Status: pass, fail, blocked, not run. Include browser/version, device or simulated width, input key/touch/gamepad, theme, reduced motion, state, network fixture, and when relevant renderer. Choose meaningful boundaries rather than testing every Cartesian combination. Cover happy paths, direct and return navigation, rapid/racing inputs, refresh/resize/orientation, persistence, keyboard/focus/zoom, reduced motion, network/asset/API failures, duplicate submit/cancel/retry, empty/boundary states, and release/runtime/telemetry when applicable. Account for all user-visible routes and explicitly list exclusions.

## 3. Reproduce, classify, and hand off

Worker return contract: named tested cases and command/fixture, verified findings with media, control cases, code refs, and coverage limits. Open one finding per root cause; merge duplicates without losing independent evidence. Prioritize by user impact, reachability and recovery; assign P0 critical, P1 high, P2 medium, P3 low separately from confidence. A failed test is not automatically a user bug. Inspect job logs, exact test and baseline; rerun an intermittent case once if appropriate. Repeated same-step failures deserve a finding, even when only a runner is verified. Change one variable at a time to isolate candidate causes. Keep possible causes and unverified risks separate from observed outcomes. Verify serious findings independently or label the limitation. Do not weaken checks for a pass.

Use this finding contract:
- **Stable ID; priority; confidence; status** (confirmed user path, confirmed test/artifact, or hypothesis).
- **Impact; exact route/checkpoint and setup; numbered repro; expected; observed**.
- **Evidence:** exact commit/tree, engine/version, dimensions/input/state, link to source lines and attributable proof (log excerpt, screenshot, trace, fixture), plus controls and limits.
- **Patch direction; acceptance test:** expected behavior and failure it must prevent, including repeat or on-device verification when needed.
- **Owner lane** (release, UI, backend, analytics, game) and dependencies, not an assigned person unless asked.

## 4. Finish the checkpoint

Deliver one ranked, evidence-linked report: executive recommendation, findings, passed surface matrix, known untested limits and exact scope. Keep implementation separate unless authorized. Sanitize captures and measurements; no secrets, real visitor payloads, raw IDs, signed endpoints, or machine-specific paths in user deliverables. Preserve both an easily reviewed report and the above structured ledger when another agent will implement fixes. End with what to verify before declaring each issue fixed. When building a reference run, attach retrospective notes on which checks produced signal, which were blocked or redundant, and what should become a reusable probe rather than undocumented manual work.

For high-signal regression coverage, test lost acknowledgements/replay with a stable request ID, metadata failure after partial persistence, accurate internal versus external telemetry, fallback deployment manifests including server APIs, and rapid or mobile interactions. Aggregate jobs can fail because of upstream dependent cases: isolate the failing step and compare exact build/engine/OS/viewport/state with a passing control. A CI-specific failure does not establish physical-device failure. Screenshots of successes are controls, not failure evidence. For agent handoffs, emit a JSON ledger matching [ledger-contract.md](references/ledger-contract.md), alongside the human-readable report. Run `python scripts/validate_ledger.py <ledger.json>` to check structural integrity; passing the script does not verify evidence truth.
