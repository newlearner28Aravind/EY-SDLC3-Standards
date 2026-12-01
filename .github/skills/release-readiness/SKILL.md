---
name: release-readiness
description: Prepare a verifiable release summary with evidence, configuration changes, user impact, and rollback considerations.
---

# Release readiness

Before a release, confirm:

- The accepted requirement and user-visible changes are summarized.
- Relevant tests/builds have run and results are recorded.
- API compatibility, configuration, dependency, and data migration impacts are identified.
- Security/privacy review is complete for sensitive changes; no secrets or customer data are included.
- Known risks, monitoring/verification steps, and rollback approach are documented.
- Human approval and repository/environment permissions are in place.

This project currently defines no deployment pipeline or production environment. Do not claim a release was deployed or is operationally ready without verifying the actual target repository's controls.

