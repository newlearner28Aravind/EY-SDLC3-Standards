---
name: test-and-verify
description: Translate acceptance criteria into focused, deterministic tests and run the project's configured verification commands.
---

# Test and verify

1. Map each acceptance criterion to an observable test or check.
2. Inspect existing tests and use the smallest applicable test structure.
3. For backend changes, add or update pytest/TestClient coverage and run `pytest` from `backend/`.
4. For frontend changes, run `npm run build` from `frontend/`; do not describe the build as a test.
5. Run configured checks, capture failures, and distinguish environment blockers from code failures.
6. Report commands, outcomes, and any checks not configured or not run.

Test meaningful success, validation, not-found, error, and boundary behavior when relevant. Avoid brittle implementation-coupled tests. Do not claim an 80% coverage result unless coverage tooling is configured and executed.

