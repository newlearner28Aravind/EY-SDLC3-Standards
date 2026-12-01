---
name: Release Readiness
description: Assemble evidence and outstanding risks for a proposed release without deploying it.
agent: Test Engineer
---

Assess release readiness without deploying.

Change/release: ${input:release:Describe the change or release candidate}

Inspect the diff, test/build evidence, manifests, and relevant delivery/security guidance. Summarize user impact, validations run, configuration/dependency/migration impacts, open risks, required approvals, operational verification, and rollback considerations. Distinguish verified controls from recommendations. State clearly if deployment infrastructure is absent or not inspected.

