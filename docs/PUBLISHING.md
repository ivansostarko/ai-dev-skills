# Publishing the skills

The GitHub repository **is** the package. Every channel below reads from it, so the workflow is: validate → push → tag a release → (optionally) submit to directories.

---

## 0. One-time setup

```bash
cd ai-dev-skills
git init -b main
git add .
git commit -m "feat: initial skills collection with code-review"

# create the public repo and push (GitHub CLI)
gh repo create ivansostarko/ai-dev-skills --public --source . --push \
  --description "Open-source AI agent skills for software development"

# make it discoverable
gh repo edit --add-topic agent-skills --add-topic claude-skills \
  --add-topic claude-code --add-topic ai-agents --add-topic skill-md
```

In repository **Settings → General**, enable *Issues* and *Discussions*. CI (`.github/workflows/validate.yml`) runs automatically on every push and PR.

---

## 1. Validate before every release

```bash
python3 scripts/validate-skills.py
claude plugin validate .              # optional, needs Claude Code
gh skill publish --dry-run            # optional, needs GitHub CLI with skill support
```

---

## 2. Release a version

1. Bump `version` in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`.
2. Update `CHANGELOG.md`.
3. Commit, tag and release:

```bash
git commit -am "chore: release v1.1.0"
git tag v1.1.0 && git push --follow-tags
gh release create v1.1.0 --generate-notes
```

Or let the GitHub CLI do it interactively (validates, adds the `agent-skills` topic, creates the tag and release):

```bash
gh skill publish --tag v1.1.0
```

Use semantic versioning: new skill = minor, fix/wording = patch, renamed/removed skill = major.

---

## 3. Distribution channels

### A. skills.sh / `npx skills` (works in 40+ agents, no submission)

Any public repo with `skills/*/SKILL.md` is installable immediately:

```bash
npx skills add ivansostarko/ai-dev-skills                     # pick interactively
npx skills add ivansostarko/ai-dev-skills --skill code-review # one skill
npx skills add ivansostarko/ai-dev-skills@v1.0.0              # pinned version
npx skills add ivansostarko/ai-dev-skills --list              # list skills
```

The skill appears on skills.sh once people start installing it.

### B. Claude Code plugin marketplace (this repo is one)

Users run, inside Claude Code:

```
/plugin marketplace add ivansostarko/ai-dev-skills
/plugin install ai-dev-skills@ai-dev-skills
```

Skills are then available as `/ai-dev-skills:code-review` and are also auto-invoked when relevant.

### C. Manual install (any agent)

Copy a skill folder into the agent's skills directory, for example:

| Agent | Personal skills folder | Project skills folder |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex CLI | `~/.codex/skills/` | `.codex/skills/` |
| Others | see the agent's docs (most read `SKILL.md`) | |

### D. Claude.ai / Claude app (upload)

Zip one skill folder (`SKILL.md` at the top level of the folder) and upload it in Claude's skill settings, or share the zip so others can.

```bash
cd skills && zip -r ../code-review.zip code-review
```

Optionally attach the zips to each GitHub release:

```bash
for d in skills/*/; do n=$(basename "$d"); (cd skills && zip -qr "../dist/$n.zip" "$n"); done
gh release upload v1.1.0 dist/*.zip
```

### E. Open directories and registries (optional, for reach)

| Directory | How to list |
|---|---|
| agentskill.sh | Submit the repo URL on its `/submit` page (automated scoring) |
| SkillMD (skillmd.com) | `skillmd login` then `skillmd publish ./skills/code-review` |
| ClawHub | `clawhub skill publish ./skills/code-review` |
| Anthropic plugin directory | Submit through Anthropic's developer portal (human review) |
| Awesome lists | Open a PR adding the repo to "awesome-agent-skills"-style lists on GitHub |

These services change quickly. Check each site's current instructions before submitting.

---

## 4. Promote

- Pin the repo on your GitHub profile.
- Post the install command (`npx skills add ivansostarko/ai-dev-skills`) on LinkedIn / X / dev.to.
- Add a short demo GIF of a skill in action to the README.

---

## Checklist

- [ ] `python3 scripts/validate-skills.py` passes
- [ ] README skills table updated
- [ ] CHANGELOG updated
- [ ] Versions bumped in both manifests
- [ ] Tag + GitHub release created
- [ ] Topics set (`agent-skills`, `claude-skills`)
- [ ] `npx skills add ivansostarko/ai-dev-skills --list` shows every skill
