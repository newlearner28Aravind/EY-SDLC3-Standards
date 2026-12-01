---
name: sdlc-change
description: Apply the portal team's repeatable lifecycle for a feature, bug fix, or maintenance change from request through release readiness.
---

# SDLC change workflow

Use this workflow for a new feature, bug fix, or material maintenance change.

1. **Understand:** identify the user outcome, current behavior, acceptance criteria, constraints, and non-goals. Ask about ambiguous behavior that materially changes UX, data, or operations.
2. **Trace:** inspect relevant source, tests, manifests, and the project instructions. Map each criterion to its owning layer.
3. **Design:** choose the smallest compatible change. Identify API contracts, validation, failure cases, data/privacy implications, and any required decision or approval.
4. **Implement:** follow nearby patterns, keep the diff focused, and preserve unrelated behavior.
5. **Verify:** add focused tests; run the smallest relevant checks and CI-equivalent checks. Report exact commands and limitations.
6. **Review:** check the diff for regressions, secret/data exposure, architectural drift, and missing evidence. Request human review for behavior and security-sensitive changes.
7. **Prepare release:** document user-facing impact, configuration/migration needs, rollback, and monitoring when applicable. Do not claim deployment readiness if those controls do not exist.

For this portal, backend tests run from `backend/` using pytest. Frontend changes are verified with `npm run build` from `frontend/`; there is currently no frontend test runner.

