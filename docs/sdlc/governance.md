# Governance and continuous improvement

## Roles

Assign named owners in the adopting application repository:

- **Product owner:** owns outcomes, acceptance criteria, prioritization, and behavioral decisions.
- **Technical owner:** maintains architecture, dependencies, and compatibility decisions.
- **Implementer:** delivers the scoped change and verification evidence.
- **Reviewer:** independently reviews behavior, tests, and maintainability.
- **Security/privacy reviewer:** reviews changes involving sensitive data, access, external integrations, secrets, or deployment.
- **Release/operations owner:** authorizes and verifies changes in target environments.

One person may hold more than one role in a small team, but changes should still receive appropriate independent review for their risk.

## Exceptions

When a standard cannot be followed, record the reason, affected risk, compensating measure, accountable owner, and review/expiry date in the pull request or decision record. Do not turn temporary exceptions into undocumented conventions.

## Metrics and review cadence

Use evidence that supports improvement rather than vanity targets. Teams may track lead time, change failure rate, recovery time, escaped defects, test reliability, dependency remediation, and review turnaround when those data are available and responsibly collected.

Review this framework at least quarterly and after material architecture, regulatory, security, or tooling changes. Confirm documentation matches actual CI, repository settings, and application behavior. Remove or revise obsolete controls promptly.

## Enforcement boundary

This repository supplies guidance, templates, and example workflows. GitHub instructions and Copilot assets guide behavior; they do not block unsafe code or guarantee compliance. Automated jobs enforce only their configured checks, and branch protection applies only when administrators enable it.

