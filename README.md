# AI Dev Skills

[![Validate skills](https://github.com/ivansostarko/ai-dev-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/ivansostarko/ai-dev-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-SKILL.md-8A2BE2)](docs/WRITING-SKILLS.md)

An open-source collection of **AI agent skills for software development**. Each skill is a folder with a `SKILL.md` file in the open Agent Skills format. Agents load them when a task matches, so the same skill works in Claude Code, Cursor, Codex, GitHub Copilot, Gemini CLI, Cline and other agents that read `SKILL.md`.

## Skills

| Skill | What it does | Install |
|---|---|---|
| [code-review](skills/code-review/SKILL.md) | Reviews a diff, PR or branch for bugs, security issues and missing tests; reports prioritized findings with fixes | `npx skills add ivansostarko/ai-dev-skills --skill code-review` |

*More coming. See [Contributing](#contributing).*

## Install

**Any agent (recommended)**

```bash
npx skills add ivansostarko/ai-dev-skills
```

**Claude Code (plugin marketplace)**

```
/plugin marketplace add ivansostarko/ai-dev-skills
/plugin install ai-dev-skills@ai-dev-skills
```

**Manual**

Copy a folder from `skills/` into your agent's skills directory, e.g. `~/.claude/skills/` (personal) or `.claude/skills/` (per project).

**Claude app**

Download the skill's `.zip` from [Releases](https://github.com/ivansostarko/ai-dev-skills/releases) and upload it in Claude's skill settings.

## Use

Just ask naturally. The agent picks the skill from its description:

> Review the changes on this branch before I open a PR.

In Claude Code you can also call it directly: `/ai-dev-skills:code-review`.

## Repository structure

```
ai-dev-skills/
├── .claude-plugin/
│   ├── plugin.json          # Claude Code plugin manifest
│   └── marketplace.json     # Claude Code marketplace catalog
├── .github/workflows/
│   └── validate.yml         # CI: validates every skill
├── skills/
│   └── code-review/
│       ├── SKILL.md
│       └── references/checklist.md
├── templates/
│   └── SKILL.template.md    # start new skills from this
├── scripts/
│   └── validate-skills.py   # local + CI validator
├── docs/
│   ├── WRITING-SKILLS.md    # how to write a skill
│   └── PUBLISHING.md        # how to release and publish
├── CLAUDE.md                # instructions for coding agents in this repo
├── CONTRIBUTING.md
├── CHANGELOG.md
└── LICENSE
```

## Create a new skill

```bash
mkdir -p skills/my-skill
cp templates/SKILL.template.md skills/my-skill/SKILL.md
# edit name/description and instructions
python3 scripts/validate-skills.py
```

Full guide: [docs/WRITING-SKILLS.md](docs/WRITING-SKILLS.md)

## Publish

Push to GitHub, tag a release, and the skills are installable everywhere. Step-by-step instructions for skills.sh, the Claude Code marketplace, the Claude app and other skill directories: **[docs/PUBLISHING.md](docs/PUBLISHING.md)**

## Contributing

Pull requests with new skills are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Every skill must pass `python3 scripts/validate-skills.py`.

## License

[MIT](LICENSE) © Ivan Sostarko
