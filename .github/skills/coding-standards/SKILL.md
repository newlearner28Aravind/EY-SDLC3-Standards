---
name: coding-standards
description: Apply the Reliance Digital Store Operations Portal coding conventions and architecture boundaries when implementing or reviewing changes.
---

# Coding standards

Read `.github/copilot-instructions.md`, matching `.github/instructions/*.instructions.md`, and nearby source/tests before acting.

- Keep API routes thin in `backend/app/main.py`, catalogue behavior in `backend/app/services/product_service.py`, and Pydantic response validation in `backend/app/models.py`.
- Keep frontend HTTP calls in `frontend/src/api.js`; preserve UI state behavior in `frontend/src/App.jsx`.
- Follow adjacent naming, formatting, and error handling. Avoid unrelated refactors, unconfigured tooling, and unnecessary dependencies or abstractions.
- Preserve established product list/search/low-stock behavior and the 404 contract unless requirements explicitly change them.
- Surface errors explicitly. Avoid broad exception catches and silent or success-shaped fallbacks.
- Do not assume persistence, authentication, authorization, customer data, or deployment controls exist.
- Add focused tests for changed behavior. Run pytest from `backend/`; run `npm run build` from `frontend/` for frontend changes.
- State validation outcomes and enforcement gaps accurately.

