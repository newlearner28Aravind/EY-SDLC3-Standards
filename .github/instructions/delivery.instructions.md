---
name: "Reliance Digital Delivery"
description: "Keep pull requests, CI, releases, and operational changes verifiable."
applyTo: ".github/workflows/**/*,.github/PULL_REQUEST_TEMPLATE.md,docs/sdlc/**/*"
---

# Delivery expectations

- CI must run on pull requests and the protected default branch. The current example checks backend tests and the frontend production build.
- Use least-privilege workflow permissions, bounded job timeouts, supported runtimes, and explicit dependency installation.
- A green CI run does not replace human review, acceptance checks, or repository branch protection.
- Do not claim that a status check is required until branch protection/rulesets are configured and verified in GitHub.
- Production deployment, approvals, environments, artifact retention, secrets, monitoring, and rollback are not configured by this project baseline. Add them only with explicit environment ownership and release authorization.
- Document manual steps and remaining risks in the release record. Never deploy from an unreviewed or unverified change.

