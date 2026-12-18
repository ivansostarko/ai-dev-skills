# Contributing

Thanks for helping grow the collection.

## Adding a skill

1. Fork and create a branch: `feat/skill-<name>`.
2. Copy the template: `mkdir -p skills/<name> && cp templates/SKILL.template.md skills/<name>/SKILL.md`.
3. Follow [docs/WRITING-SKILLS.md](docs/WRITING-SKILLS.md) and the rules in [CLAUDE.md](CLAUDE.md).
4. Test the skill on a real task in at least one agent and describe the result in your PR.
5. Run `python3 scripts/validate-skills.py`.
6. Add your skill to the README table and `CHANGELOG.md`.
7. Open a pull request.

## Acceptance criteria

- Solves one clear development task.
- Description states what it does and when to use it.
- Has a numbered workflow, an output format and a verification step.
- No secrets, proprietary code or personal data.
- Licensed under the repository license (MIT).

## Reporting problems

Open an issue with the skill name, the agent you used, what you asked, and what went wrong.
