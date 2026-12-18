# CLAUDE.md

Guidance for Claude (and other coding agents) working in this repository.

## What this repo is

`ai-dev-skills` is an open-source collection of **Agent Skills** for software development. Each skill is a folder under `skills/` containing a `SKILL.md` (YAML frontmatter + Markdown instructions) and optional supporting files. The repo is simultaneously:

- a plain Agent Skills repo (installable with `npx skills add ivansostarko/ai-dev-skills`),
- a Claude Code plugin (`.claude-plugin/plugin.json`, repo root is the plugin),
- a Claude Code plugin marketplace (`.claude-plugin/marketplace.json`).

## Layout

```
skills/<skill-name>/SKILL.md        required, one per skill
skills/<skill-name>/references/     optional long-form docs the skill links to
skills/<skill-name>/scripts/        optional helper scripts the skill runs
templates/SKILL.template.md         starting point for new skills
scripts/validate-skills.py          validator (also runs in CI)
docs/                               authoring and publishing guides
.claude-plugin/                     plugin + marketplace manifests
```

## Rules when adding or editing a skill

1. Folder name == frontmatter `name`. Lowercase, digits, single hyphens, max 64 chars.
2. `description` says **what** the skill does **and when** to use it (trigger phrases). Max 1024 chars. This is the only text an agent sees before deciding to load the skill, so make it specific.
3. Keep `SKILL.md` under ~500 lines. Move checklists, long examples and reference material into `references/` and link with a relative path.
4. Instructions are imperative and concrete: numbered workflow, exact commands, a defined output format, and a verification step.
5. No secrets, tokens, internal URLs or customer data in any skill.
6. Scripts in `scripts/` must be non-interactive, documented at the top, and work without network access unless the skill clearly states otherwise.
7. Update the skills table in `README.md` and add a line to `CHANGELOG.md`.
8. Bump `version` in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` when releasing.

## Commands

```bash
python3 scripts/validate-skills.py      # must pass before committing
claude plugin validate .                # if Claude Code is installed
npx skills add . --list                 # check the skills CLI discovers every skill
```

## Commit style

Conventional Commits: `feat(skill): add test-writer`, `fix(code-review): broken link`, `docs: publishing guide`.
