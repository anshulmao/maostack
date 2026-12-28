# Maostack

Anshul's versioned personal agent toolkit. This private repository is the shared source of truth for portable skills, scripts and reusable workflows. It is not a dump of conversations, secrets or machine-specific configuration.

## Skills

| Skill | Purpose |
| --- | --- |
| [Orchestrate](skills/orchestrate/SKILL.md) | Plan, delegate, integrate and verify complex tasks |
| [Checkpoint Audit](skills/checkpoint-audit/SKILL.md) | Coordinate an evidence-backed software audit at an exact revision |
| [Release Gate](skills/release-gate/SKILL.md) | Verify an approved release through CI, merge and production |
| [Anshul Writing Voice](skills/anshul-writing-voice/SKILL.md) | Turn spoken brain dumps into lightly edited writing |
| [Career Company Research](skills/career-company-research/SKILL.md) | Produce verified company and role research briefs |
| [Revise Document](skills/revise-document/SKILL.md) | Agree changes to a contract, report or deck, edit a new version and prove what moved |
| [Update in Place](skills/update-in-place/SKILL.md) | Update a live workbook in the same file without losing edits |
| [Clear My Plate](skills/clear-my-plate/SKILL.md) | Turn meeting notes and open threads into finished work |
| [Deep Review](skills/deep-review/SKILL.md) | Review a whole project against its intent and simplify it (draft, not run yet) |

The orchestration skill includes a [routing guide](skills/orchestrate/references/maostack-index.md), [worker contract](skills/orchestrate/references/worker-contract.md) and [workflow recipes](skills/orchestrate/references/workflow-recipes.md). The existing design skills UI UX Pro Max and Extract Taste are external dependencies; see [design and other dependencies](docs/dependencies.md).

## Use in any workspace

Clone this repository with an authorized GitHub account. Read [AGENTS.md](AGENTS.md) and the relevant skill's SKILL.md, or install the skill directory using the target agent platform's supported mechanism. Each skill folder is portable: preserve its relative references, scripts and assets. Git versioning does not automatically install or sync skills across agent products. Check discovery in each actual environment after installation. Never copy account credentials or overwrite local modifications automatically.

## Contribute

Send other agents this repository link and ask them to follow [CONTRIBUTING.md](CONTRIBUTING.md). Keep new and updated skills in separate branches/PRs, respect existing contents, include validation and keep the repository private. See the [agent handoff prompt](docs/agent-handoff.md).

Run `python3 scripts/validate_skills.py` before submitting. This checks naming/frontmatter and basic package structure, not factual accuracy or safe runtime behavior. Run each skill's specific tests as applicable.

`scripts/maocheck.py` holds the read-only file checks used by Revise Document and Update in Place (Python 3.8 or later, nothing to install). Edit that copy only, then copy it into both skills. `python3 scripts/test_maocheck.py` tests it and fails if a copy is out of date. Prompts for trying the skills are in [skill test cases](docs/skill-test-cases.md).
