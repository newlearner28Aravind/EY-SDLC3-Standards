# EY SDLC Level 3 Standards

A reusable, project-aware software delivery framework for the Reliance Digital Store Operations Portal. It gives the team consistent guidance across discovery, design, implementation, verification, release, and maintenance, with GitHub Copilot instructions, agents, skills, prompts, and CI examples.

## What Level 3 means here

This repository describes a defined, repeatable, evidence-based delivery process. It is a team framework, not a certification claim. Instructions guide contributors and AI assistants; only configured automation and repository controls provide technical enforcement.

## Repository map

```text
.github/
  copilot-instructions.md       Always-on project context for Copilot
  agents/                       Specialist Copilot agents
  instructions/                 Path-scoped engineering guardrails
  skills/                       Reusable, task-specific guidance
  prompts/                      Repeatable lifecycle workflows
  workflows/                    CI checks
  dependabot.yml                Dependency update proposals
  ISSUE_TEMPLATE/               Structured work intake
  PULL_REQUEST_TEMPLATE.md      Review and evidence checklist
docs/
  sdlc/                         Lifecycle, architecture, quality, security,
                                delivery, and operations standards
```

## How to use

1. Copy or adapt `.github/` and `docs/sdlc/` into the application repository; retain its existing source code and architecture.
2. Read [the lifecycle guide](docs/sdlc/lifecycle.md) and agree on the team's ownership, review, and release policies.
3. Use a matching [Copilot agent](.github/agents/), [skill](.github/skills/), or [prompt workflow](.github/prompts/) for the task. The guidance does not replace human review.
4. Configure branch protection and required status checks in GitHub repository settings; a workflow file alone does not make checks mandatory.
5. Tailor commands and controls to the repository. The example pipeline reflects the current Python 3.11+ FastAPI backend and React 18/Vite JavaScript frontend.

## Project facts this framework is based on

- The backend is a FastAPI application. `backend/app/main.py` composes the API and owns thin route handlers; `backend/app/services/product_service.py` owns in-memory catalogue operations; `backend/app/models.py` defines Pydantic response validation.
- The frontend is a separate React/Vite application. `frontend/src/api.js` is the HTTP boundary; `frontend/src/App.jsx` owns loading, search, error, and product-table state.
- The catalogue is in memory; no database, authentication, authorization, or customer-record workflow is established by the current application.
- Backend tests use pytest and FastAPI `TestClient`. The frontend currently has a production build command but no configured test or lint runner.
- The example CI workflow runs backend tests and a frontend production build. It does not claim coverage enforcement, vulnerability scanning, deployment, or branch protection.

## Framework sections

- [SDLC lifecycle and required evidence](docs/sdlc/lifecycle.md)
- [Architecture and change boundaries](docs/sdlc/architecture.md)
- [Coding standards](docs/sdlc/coding-standards.md)
- [Testing and quality strategy](docs/sdlc/testing.md)
- [Security and privacy guardrails](docs/sdlc/security.md)
- [CI/CD, release, and operations](docs/sdlc/delivery-operations.md)

## Adoption and tailoring

Treat these files as a baseline. Before adopting them in another project, replace the project-specific architecture and commands, verify every claimed control, and keep guidance aligned with actual tooling. Do not copy credentials, customer information, or production data into this standards repository.

