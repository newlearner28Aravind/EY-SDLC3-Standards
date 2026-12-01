---
name: "Reliance Digital Security and Privacy"
description: "Minimize data exposure and preserve secure change boundaries."
applyTo: "**/*"
---

# Security and privacy guardrails

- The current application is product-catalogue focused. It has no demonstrated customer-record workflow, authentication, authorization, or persistent database. Do not assume otherwise.
- Do not collect or persist customer data unless a reviewed requirement explicitly needs it. Document purpose, minimum fields, access, retention, deletion, validation, and user impact before implementation.
- Never commit credentials, tokens, private keys, customer records, or production data. Use the approved secret store and least-privilege credentials.
- Do not place sensitive data in logs, URLs, telemetry, exception details, or client-visible errors. Return generic errors at public boundaries and preserve actionable internal diagnostics without sensitive values.
- Validate untrusted inputs at the API boundary, constrain queries and file/network operations, and encode data for the output context using framework-supported patterns.
- Keep CORS origins explicit. Do not use wildcard origins with credentials. Review any change to CORS, authentication, authorization, or data access as security-sensitive.
- Treat dependency, workflow, and permissions changes as security-sensitive. Pin/review actions and packages according to team policy; use least-privilege workflow permissions.
- Security guidance is not itself a preventive control. Verify the actual runtime configuration, CI jobs, repository settings, and deployment controls.

