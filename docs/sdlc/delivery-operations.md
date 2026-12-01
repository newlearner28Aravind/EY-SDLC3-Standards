# CI/CD, release, and operations

## Continuous integration

This standards repository's `.github/workflows/ci.yml` validates the framework files and local Markdown links. It does not execute the portal application tests because application source is not stored here.

For adoption in the portal repository, configure CI to run:

- Backend tests on Python 3.11 using dependencies pinned in `backend/requirements.txt`.
- Frontend production build on Node.js 20 using the frontend package manifest.

The framework repository includes no deploy pipeline. Its application checks and release workflow must be adapted and committed to the application repository where the source and deployment environment exist.

The example application checks do not run coverage, linting, dependency vulnerability scanning, deployment, or production smoke checks. Keep workflow permissions least-privileged and add jobs only when supported by maintained tooling and team ownership.

## Required status checks

GitHub Actions workflow definitions do not make a check mandatory. Repository administrators must configure branch protection or rulesets for the default branch, require pull requests/reviews and selected CI checks, and verify those settings. No such setting is implied by these files.

## Dependency updates

`.github/dependabot.yml` proposes weekly updates for pip, npm, and GitHub Actions. Review each update for compatibility and security impact; merge only after relevant checks and review pass. Add lockfiles and lockfile-based CI when the team adopts a reproducible installation policy.

## Release practice

For each release:

1. Confirm the change is accepted, reviewed, and has passing relevant checks.
2. Record user-visible changes, compatibility considerations, dependencies, and configuration/migration requirements.
3. Assign a release owner and get approvals for the target environment.
4. Verify backup/migration safety and rollback options when stateful systems exist.
5. Use scoped environment credentials and auditable deployment automation.
6. Run post-deployment smoke checks and monitor health/user impact.
7. Record outcome and create follow-up work for defects or risks.

## Operations baseline and gaps

The current starter has a `/health` endpoint but no configured deployment, monitoring/alerting, on-call, production environment, backup/restore, or incident-response automation. Treat these as adoption work for a real production service, not as controls already in place. Do not add a deployment workflow until target environment, owner, secrets, approval, and rollback requirements are explicit.

