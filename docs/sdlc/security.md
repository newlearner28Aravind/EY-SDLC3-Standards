# Security and privacy guardrails

## Current security context

The current app exposes a product catalogue and inventory view. The repository does not establish a customer-record workflow, database, authentication, authorization, production deployment, or security scanning pipeline. Verify actual code and configuration before relying on a control.

## Data handling

- Require an approved purpose before collecting or persisting customer information.
- Minimize fields and retention; document access, validation, use, deletion, and owner.
- Never put credentials, tokens, private keys, customer information, or production data in source control, logs, test fixtures, screenshots, or client-visible errors.
- Avoid logging request bodies or sensitive identifiers. Use generic client responses and actionable, redacted internal diagnostics.

## Application boundaries

- Validate all untrusted input at the API boundary and constrain values to the feature's needs.
- Preserve explicit CORS origins. Do not combine wildcard origins with credentials.
- Keep authorization decisions server-side if identity/access is introduced; do not treat UI hiding as authorization.
- Encode values for their output context and use framework-supported safe query/serialization patterns.
- Review changes to network access, file paths, CORS, credentials, error details, and data persistence.

## Dependencies and automation

- Review dependency sources, versions, licenses, and known advisories under team policy.
- Keep workflow permissions minimal. Do not pass untrusted pull-request content to privileged workflows or expose deployment secrets to untrusted jobs.
- Store CI/deployment credentials in scoped GitHub secrets/environments or an approved secret manager, never in YAML.
- Dependabot update proposals require review and CI; automated updates are not automatically safe.

## Security review

For sensitive changes, include a data-flow summary, abuse/misuse cases, mitigations, and verification evidence. Security review is read-only and authorized; do not probe unrelated systems or claim exploitability without evidence. Distinguish recommendations from controls that are actually configured.

## Limitations

These are contributor guardrails, not a substitute for technical controls, threat modeling, incident response, access reviews, or compliance review. Configure and verify controls in the target application and GitHub repository.

