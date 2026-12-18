# Writing a skill

## 1. Create the folder

```bash
mkdir -p skills/my-skill
cp templates/SKILL.template.md skills/my-skill/SKILL.md
```

Rename `name:` in the frontmatter to `my-skill` (must equal the folder name).

## 2. Anatomy of SKILL.md

```markdown
---
name: my-skill                # required, = folder name
description: What + when.     # required, <= 1024 chars
license: MIT                  # optional
metadata:                     # optional, free-form
  author: ivansostarko
  version: "1.0.0"
---

# Title
Goal and quality bar.

## When to use
## Workflow
## Output format
## Rules
```

## 3. How agents load skills (progressive disclosure)

1. At startup the agent reads only `name` + `description` of every skill.
2. When a task matches the description, it loads the full `SKILL.md`.
3. Files in `references/` or `scripts/` are read or run only when `SKILL.md` points to them.

So: **the description decides whether the skill is ever used.** Include the verbs and phrases a user would actually type ("review this PR", "write tests for").

## 4. Good practice

- One skill = one job. Split broad skills.
- Write the workflow as numbered, testable steps.
- Always include a verification step (run tests, re-read output, lint).
- Show the exact output format.
- Prefer exact commands over vague advice.
- Put long checklists in `references/` to keep context small.
- Test the skill on a real task in at least two agents (e.g. Claude Code and Cursor/Codex) before publishing.

## 5. Validate

```bash
python3 scripts/validate-skills.py
```

## 6. Register it

- Add a row to the **Skills** table in `README.md`.
- Add an entry in `CHANGELOG.md`.

Nothing needs to change in `marketplace.json`: the plugin entry points at the repo root, so every folder in `skills/` is included automatically.
