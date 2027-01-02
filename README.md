# Maostack

Anshul’s personal agent skills. Each folder in [skills/](skills/) is a self-contained package. Read its `SKILL.md` or install the whole folder with your agent platform’s skill installer. For Codex, copy the folder into `~/.agents/skills/` or the project’s `.agents/skills/`. Cloning this repository does not install or sync skills across devices.

To add or update a skill, open a focused PR under `skills/<name>/` with `SKILL.md` and only the resources it needs. Include a quick test and preserve existing workflows. Review staged files before pushing. Never commit credentials, private records, client data or third-party packages. Install separately licensed third-party skills from their own sources.
