# Coding standards

## General

- Follow the language, formatting, naming, and error-handling patterns of nearby code.
- Prefer focused, readable changes and cohesive functions. Avoid unrelated refactors, duplicated logic, unnecessary abstractions, and dependencies without a demonstrated need.
- Preserve existing behavior and validation unless acceptance criteria explicitly require a change.
- Use types and framework validation at boundaries. Keep API responses in declared Pydantic models.
- Surface failures through established error paths. Do not swallow exceptions, add broad catch-all handlers, or convert failure into plausible success.
- Keep comments limited to non-obvious intent; keep documentation aligned with the implementation.
- Do not claim formatter, linter, test, coverage, or privacy enforcement unless configuration exists and has been run.

## Python and FastAPI

- Use Python 3.11+ syntax compatible with the project's declared baseline.
- Keep composition and thin route handlers in `backend/app/main.py`.
- Keep catalogue operations in `backend/app/services/product_service.py`.
- Keep request/response data contracts and validation in `backend/app/models.py`.
- Use FastAPI `HTTPException` at the API boundary for HTTP errors; preserve the unknown-product 404 contract unless approved requirements change it.
- Keep list operations' inactive-product filtering, case-insensitive trimmed name search, and low-stock comparison consistent with current behavior.

## JavaScript and React

- Use the existing React 18 and Vite patterns; no TypeScript or formatter/linter is currently configured.
- Keep HTTP calls in `frontend/src/api.js`, component state/rendering in `frontend/src/App.jsx`, and bootstrap in `frontend/src/main.jsx`.
- Preserve loading, error, mounted-state, search, and empty-state behavior when changing data loading.
- Use semantic HTML, labels, accessible names, and keyboard-operable controls.

## Configuration and dependencies

- Do not add a dependency for functionality already provided by the stack.
- Include a clear rationale, compatibility review, and verification for dependency changes.
- Keep secrets and environment-specific sensitive values outside source control.

