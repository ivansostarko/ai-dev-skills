---
name: code-review
description: Review a code change (diff, pull request, branch or set of files) for bugs, security issues, readability and test coverage, and report prioritized findings. Use when the user asks to review code, check a PR, look over a diff, or "find problems" in changed code.
license: MIT
metadata:
  author: ivansostarko
  version: "1.0.0"
  tags: [review, quality, security]
---

# Code Review

Review a code change the way a careful senior engineer would: find the problems that matter, explain why they matter, and propose concrete fixes. Do not rewrite the code unless asked.

## When to use

- "Review this PR / diff / branch"
- "Is this code OK to merge?"
- "Find bugs in these changes"

Not for: writing new features, formatting-only cleanup, or whole-repository audits (scope to the change).

## Workflow

1. **Establish scope.** Identify exactly what changed.
   - Git branch: `git diff --merge-base origin/main...HEAD` (fallback: `git diff main...HEAD`).
   - Pull request: `gh pr diff <number>`.
   - Files given directly: review those files only.
2. **Understand intent.** Read the PR description, commit messages and any linked issue. If intent is unclear, state your assumption at the top of the review.
3. **Read surrounding code.** For each changed function, read its callers and callees before judging it. Most real bugs live at the boundary between changed and unchanged code.
4. **Check against the checklist** in [references/checklist.md](references/checklist.md). Work through categories in order: correctness, security, data and concurrency, error handling, tests, readability.
5. **Verify before reporting.** For each candidate finding, confirm it with a concrete failing input or execution path. Drop anything you cannot justify. If tests exist and can run, run them.
6. **Report** using the output format below.

## Severity

| Level | Meaning |
|---|---|
| 🔴 Blocker | Wrong behaviour, data loss, security hole, crash. Must fix before merge. |
| 🟠 Major | Likely bug under realistic conditions, missing tests for risky logic. |
| 🟡 Minor | Readability, naming, small inefficiency, unclear error message. |
| 💬 Nit | Style or preference. Mark optional. Keep these few. |

## Output format

```markdown
## Review summary
<1–3 sentences: overall verdict (approve / approve with changes / request changes) and the main risk>

## Findings
### 🔴 <short title> — `path/to/file.ts:42`
**Problem:** what is wrong.
**Scenario:** concrete input or sequence that triggers it.
**Fix:** specific change (small code snippet if helpful).

### 🟠 ...

## Tests
<what is covered, what is missing, which tests you ran and their result>

## Good
<1–3 things done well — only genuine ones>
```

## Rules

- Order findings by severity, most severe first.
- Every finding cites a file and line.
- No finding without a scenario. "This might be a problem" is not a finding.
- Do not flag issues that a linter/formatter already enforces in the repo.
- Respect project conventions in `CLAUDE.md`, `CONTRIBUTING.md` or style configs over general preferences.
- If the change is large (>800 changed lines), say so and suggest splitting it; still review the riskiest parts first.
