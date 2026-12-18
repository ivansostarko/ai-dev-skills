# Code review checklist

Load this when performing step 4 of the code-review skill.

## 1. Correctness
- Does the code do what the description says?
- Off-by-one errors, boundary values (0, 1, empty, max, negative).
- Null / undefined / None handling; optional fields from external input.
- Wrong operator, inverted condition, unreachable branch.
- Changed function signature: are all callers updated?
- Time zones, locale, floating-point comparison, integer overflow.

## 2. Security
- Untrusted input reaching SQL, shell, file paths, HTML, templates, regex, deserialization.
- Missing authentication or authorization check on a new endpoint or action.
- Secrets, tokens or keys committed in code, config or tests.
- Sensitive data written to logs or error messages.
- New dependencies: maintained, pinned, from the expected registry?
- Crypto: no home-made algorithms, no MD5/SHA1 for security, secure random.

## 3. Data and concurrency
- Database migrations: reversible? Safe on a large table? Default values?
- Race conditions on shared state, check-then-act patterns.
- Transactions: partial writes on failure?
- Caching: invalidation on update?
- Idempotency of retried operations (webhooks, queues).

## 4. Error handling
- Errors swallowed silently (`catch {}`, bare `except:`).
- Resources closed on every path (files, connections, locks).
- External calls have timeouts and sensible retry behaviour.
- User-facing errors are clear and do not leak internals.

## 5. Tests
- New logic has tests, including at least one failure/edge case.
- Bug fixes include a regression test that fails without the fix.
- Tests assert behaviour, not implementation details.
- No flaky patterns (sleep-based timing, order dependence, real network).

## 6. Readability and maintainability
- Names describe intent.
- Functions do one thing; deep nesting can be flattened.
- Dead code, commented-out code, leftover debug output.
- Comments explain *why*, not *what*.
- Public API changes documented (README, changelog, docstrings).

## 7. Performance (only when relevant)
- N+1 queries, queries inside loops.
- Unbounded loads into memory (whole table, whole file).
- Work repeated per request that could be computed once.
