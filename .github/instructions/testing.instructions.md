---
name: "Reliance Digital Testing"
description: "Choose focused tests and validate against the current project tooling."
applyTo: "**/*"
---

# Test and verification guidance

- Add or update tests for behavior changed; test observable outcomes and meaningful edge cases.
- Backend: pytest and FastAPI `TestClient` under `backend/tests/`. Run from `backend/` so `app` imports resolve.
- Frontend: the current package exposes `npm run build` only. Run it from `frontend/`; do not claim frontend tests or coverage unless a test runner is added and executed.
- Run the smallest relevant test first, then the configured CI-equivalent checks. Report commands and results accurately.
- Verify API response codes, response shape, validation, and error behavior when routes change. Verify loading/error/search states when frontend fetching changes.
- Keep tests deterministic and isolated. Do not rely on external services, production data, or wall-clock timing unless explicitly controlled.
- Coverage goals apply to changed executable code only when coverage tooling is configured. Do not invent a coverage result.

