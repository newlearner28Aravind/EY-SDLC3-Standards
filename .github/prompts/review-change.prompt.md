---
name: Review Change
description: Perform a read-only, evidence-based review of the current diff against the request and project guardrails.
agent: Code Reviewer
---

Review the current change read-only. Compare it with the requested behavior, acceptance criteria, applicable project instructions, and existing architecture.

Prioritize actionable correctness, regression, security/privacy, and test-evidence findings. Include file and line references, impact, and a concise remediation. Separate confirmed defects from recommendations. Do not edit files or infer that unverified CI, coverage, or security controls are enforced.

