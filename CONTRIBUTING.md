# Contributing to Maostack

1. Fetch latest main and check the skill index before starting. Prefer extending an existing workflow over duplicates.
2. Create a descriptive branch, then put the skill under skills/<lowercase-hyphen-slug>/SKILL.md. Include YAML frontmatter with matching name and a description that tells an agent when to use it.
3. Keep reusable instructions in SKILL.md; place larger supporting notes in references/, deterministic tools in scripts/, and reusable assets in assets/. Resolve local links relative to the skill. Use portable paths and documented dependencies.
4. Include scope, invocation, inputs, outputs, a concrete workflow, acceptance checks, and safe stopping conditions. Preserve user authorization and separate planning, edits, publishing and deployment.
5. Retest with a representative synthetic or sanitized scenario; record exact tests performed and limitations. Update README and relevant index. Retain upstream attribution/license and do not copy third-party assets without permission.
6. Never commit credentials, tokens, personal chat logs, memory dumps, client data or production exports. Review every change for sensitive or proprietary material. A private repository still requires minimization.
7. Open a focused PR: what changed, when to use it, test evidence, limitations, and migration/installation notes. Do not force-push main or merge without owner approval. If concurrent changes occur, reconcile without overwriting others' work.

For new scripts, prefer deterministic and dry-run-first, no external writes by default, clear error messages and small tests; pin dependencies where needed.
