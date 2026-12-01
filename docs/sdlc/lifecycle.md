# SDLC lifecycle and evidence

## Operating model

Use a traceable, repeatable path from need to supported change. Scale review and evidence to risk, but never skip validation of user impact, data handling, or failure behavior. A stage gate means the team has recorded enough evidence to proceed; it is not an approval system unless ownership and enforcement are configured.

## 1. Intake and discovery

**Activities:** describe the user or operational problem; identify affected roles and workflows; agree on acceptance criteria, constraints, and non-goals; identify dependencies and risk.

**Evidence:** issue or approved change request with owner, acceptance criteria, priority, and unresolved decisions. Use the feature or bug issue forms.

**Exit:** the request is understandable and testable, with any material product or data decision resolved.

## 2. Analysis and design

**Activities:** inspect the actual application and tests; map requirements to layers; consider API contracts, validation, error paths, compatibility, security/privacy, accessibility, and operations; select the smallest viable design.

**Evidence:** concise design notes or a feature-plan prompt result for meaningful changes; explicit data-flow and threat considerations for sensitive changes.

**Exit:** design fits current architecture or a reviewed exception is documented. New persistence, authentication, authorization, customer-data processing, or external integrations require explicit approval.

## 3. Implementation

**Activities:** make a focused change following local conventions; keep modules cohesive; preserve intended behavior; update directly affected documentation and tests.

**Evidence:** reviewable diff linked to the requirement. Do not commit credentials, customer records, generated build outputs, or unrelated formatting churn.

**Exit:** implementation meets acceptance criteria and has focused verification.

## 4. Verification and quality

**Activities:** run focused tests first, then relevant repository checks; review success, validation, failure, and boundary paths; assess accessibility and compatibility for UI/API changes.

**Current baseline:**

- Backend: `cd backend` then `pytest`; use FastAPI `TestClient`.
- Frontend: `cd frontend` then `npm run build`. There is currently no frontend test or lint runner.
- CI example: `.github/workflows/ci.yml` runs backend pytest and frontend production build.

**Evidence:** exact commands and outcomes in the pull request. Coverage goals are not measurable unless coverage tooling is configured and run.

**Exit:** relevant checks pass or exceptions are explicitly reviewed and documented.

## 5. Review and integration

**Activities:** review behavior, architecture, tests, security/privacy, compatibility, and maintainability; resolve review comments; ensure required checks pass.

**Evidence:** human approval, linked issue/criteria, CI results, and documented exception/waiver where applicable.

**Exit:** approved change meets repository branch policies. Configure branch protection/rulesets separately; workflow YAML alone does not require checks.

## 6. Release and deployment

**Activities:** prepare release notes; identify configuration/dependency/migration impact; define deployment owner, approvals, smoke checks, monitoring, and rollback; use environment-scoped credentials.

**Evidence:** release record with version/change summary, validation, approvals, operational verification, and rollback plan.

**Exit:** authorized release owner confirms target and rollback readiness. The current portal baseline contains no deployment workflow or production environment; do not claim deployment capability.

## 7. Operate and improve

**Activities:** monitor service health and user impact; triage incidents; remediate defects and vulnerabilities; update docs and tests; periodically review pipeline and guardrails.

**Evidence:** incident/maintenance records, actionable follow-up issues, and updated standards when practices change.

**Exit:** incidents are resolved or owned, and lessons are reflected in backlog and controls.

## Definition of done

- Acceptance criteria are met and linked to the change.
- Focused tests and relevant configured checks pass, or an explicit owner-approved exception is recorded.
- API/UI contracts and errors remain intentional; directly related docs are current.
- Security and privacy impacts were considered; no secrets or customer data are exposed.
- Human review is complete and repository-required checks are satisfied.
- Release notes, configuration/migration, and rollback needs are addressed when applicable.

