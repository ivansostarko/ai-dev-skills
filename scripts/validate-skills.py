#!/usr/bin/env python3
"""Validate every skills/*/SKILL.md against the Agent Skills naming rules.

Checks:
  - SKILL.md exists and starts with YAML frontmatter
  - `name` present, lowercase letters/digits/hyphens, <= 64 chars,
    no leading/trailing/double hyphen, and equal to the folder name
  - `description` present and <= 1024 chars
  - relative links in SKILL.md point to files that exist
  - JSON manifests in .claude-plugin/ parse

Usage: python3 scripts/validate-skills.py [repo_root]
Exit code 1 on any error. No third-party dependencies.
"""
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)#\s]+)\)")


def parse_frontmatter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fields = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)  # top-level keys only
        if m:
            fields[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return fields


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    errors = []
    skills_dir = root / "skills"
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir()) if skills_dir.is_dir() else []
    if not skill_dirs:
        errors.append("no skill folders found under skills/")

    for d in skill_dirs:
        rel = d.relative_to(root)
        skill_md = d / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{rel}: missing SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if fm is None:
            errors.append(f"{rel}/SKILL.md: missing or unterminated YAML frontmatter")
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name:
            errors.append(f"{rel}/SKILL.md: 'name' is required")
        else:
            if len(name) > 64 or not NAME_RE.match(name):
                errors.append(f"{rel}/SKILL.md: invalid name '{name}' (lowercase, digits, single hyphens, max 64)")
            if name != d.name:
                errors.append(f"{rel}/SKILL.md: name '{name}' must match folder '{d.name}'")
        if not desc:
            errors.append(f"{rel}/SKILL.md: 'description' is required")
        elif len(desc) > 1024:
            errors.append(f"{rel}/SKILL.md: description is {len(desc)} chars (max 1024)")
        for target in LINK_RE.findall(text):
            if "://" in target or target.startswith("mailto:"):
                continue
            if not (d / target).exists():
                errors.append(f"{rel}/SKILL.md: broken link -> {target}")
        lines = text.count("\n")
        if lines > 500:
            print(f"warning: {rel}/SKILL.md has {lines} lines; consider moving detail to references/")

    for manifest in ("plugin.json", "marketplace.json"):
        p = root / ".claude-plugin" / manifest
        if p.exists():
            try:
                json.loads(p.read_text(encoding="utf-8"))
            except json.JSONDecodeError as e:
                errors.append(f".claude-plugin/{manifest}: invalid JSON ({e})")

    if errors:
        print("Validation FAILED:")
        for e in errors:
            print(f"  ✗ {e}")
        sys.exit(1)
    print(f"✔ {len(skill_dirs)} skill(s) valid")


if __name__ == "__main__":
    main()
