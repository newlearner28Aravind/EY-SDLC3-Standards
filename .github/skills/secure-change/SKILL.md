---
name: secure-change
description: Assess privacy and security impact and implement approved, minimal-risk changes within the portal's established controls.
---

# Secure change

- Identify data collected, processed, returned, and logged by the change.
- Treat customer information, credentials, and production data as sensitive; never commit them or expose them in logs/errors.
- The current application has no established customer-record workflow, authentication, authorization, or persistent database. Do not infer these capabilities.
- Validate untrusted values at the boundary, preserve explicit CORS origins, and use existing framework-safe response patterns.
- Escalate changes involving identity/access, persistence, external integrations, secrets, or deployment for explicit design and review.
- Inspect actual code/configuration before claiming a control exists. Use the security reviewer for an authorized read-only review.
- Record limitations and verification performed. This skill is guidance, not a technical security control.

