# Contributing

Thank you for improving this framework. Keep proposals aligned with the actual Reliance Digital Store Operations architecture and make clear which guidance is project-specific versus reusable.

## Propose a change

1. Open an issue describing the problem, intended outcome, and acceptance criteria.
2. For changes to architecture, security, lifecycle gates, or enforcement claims, explain the impact and obtain the relevant owner review.
3. Keep the change focused. Update cross-references and examples when a standard changes.
4. Run `python scripts/validate_framework.py` from the repository root.
5. Open a pull request using the template; include evidence and identify controls that remain recommendations.

## Content requirements

- Verify commands, paths, and architecture facts against the target application.
- Distinguish guidance from controls technically enforced by code, CI, or GitHub settings.
- Avoid customer information, credentials, production data, and unsupported compliance/certification claims.
- Keep examples safe, maintainable, and consistent with supported tooling.
- Do not add a license, third-party material, dependency, or CI check without an explicit rationale and review.

## Review

At least one human reviewer should approve changes to shared standards. Changes to security/privacy or CI/CD controls should include review from the responsible owner. Configure branch protection and required checks separately in GitHub.

