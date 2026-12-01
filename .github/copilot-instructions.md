# Copilot project instructions

## Purpose and source of truth

This repository contains the SDLC standards and reusable AI-assistant assets for the Reliance Digital Store Operations Portal. Use the actual target application's source, tests, and dependency manifests as authoritative; this standards repository is guidance, not application code.

Before proposing or making a change, identify the requested behavior, inspect the relevant code and tests, and read applicable files under `.github/instructions/` and `docs/sdlc/`. Do not assume a proposed control exists until its configuration is verified.

## Application architecture

- Backend: Python 3.11+, FastAPI. `backend/app/main.py` composes the app, CORS, routes, and API-boundary errors. Keep route handlers thin.
- Catalogue operations: `backend/app/services/product_service.py`. The current catalogue is held in `_PRODUCTS` in memory; do not imply persistence.
- API contracts and validation: `backend/app/models.py` uses Pydantic `Product` responses. Preserve response models and current field validation.
- Frontend: React 18, Vite, JavaScript. Keep HTTP calls and the API base URL in `frontend/src/api.js`; preserve UI loading, error, and search behavior in `frontend/src/App.jsx`.
- Backend/frontend are separate processes. The frontend calls the API directly; CORS currently allows `http://localhost:5173`.
- There is no established database, authentication, authorization, customer-data workflow, frontend test runner, coverage configuration, or deployment pipeline. Verify before relying on any of these.

## Engineering expectations

- Make a focused change; preserve unrelated behavior and follow nearby naming, formatting, and error-handling patterns.
- Do not add layers, dependencies, data stores, global error mechanisms, or tooling without a demonstrated requirement.
- Surface failures using the existing FastAPI `HTTPException` boundary or frontend `errorMessage` path. Avoid broad catches and silent fallbacks.
- Do not collect customer information unless the approved requirement needs it. Minimize and protect required data; never expose sensitive values in logs, source control, or client-visible errors.
- Keep secrets in approved secret stores and environment configuration; never hard-code them.
- Add focused tests for changed behavior. Backend tests use pytest and `TestClient`; run them from `backend/`. Until a frontend test runner exists, run `npm run build` from `frontend/`.
- Report checks actually run and their outcomes. Coverage targets are goals only unless coverage tooling is present and configured.
- For security review requests, use the security review process and report validated findings with evidence and remediation. Do not perform unauthorized testing or claim that guidance is a technical control.

## Lifecycle

Use the stage gates and evidence in `docs/sdlc/lifecycle.md`. PRs require a traceable requirement, focused implementation, relevant automated checks, and human review. Releases require explicit readiness and rollback consideration; do not deploy unless the repository and authorization support it.

