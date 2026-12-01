# Testing and quality strategy

## Principles

- Derive tests from acceptance criteria and public behavior, not implementation details.
- Prefer a small number of deterministic tests covering normal behavior, meaningful boundaries, validation, and failures.
- Keep tests independent of production data and external services. Use controlled fixtures where state or time matters.
- Test API status, response schema, and error semantics when routes change; test loading, error, and empty states when frontend fetch behavior changes.
- Treat tests as evidence, not proof of correctness or security.

## Current commands

Run backend commands from `backend/`:

```powershell
python -m pytest
python -m pytest tests/test_products.py
python -m pytest -k test_search_products
```

Run frontend validation from `frontend/`:

```powershell
npm install
npm run build
```

The current frontend package has no test or lint script. The project does not configure coverage measurement. Add those tools only through a deliberate change with manifests, CI integration, and team ownership.

## Suggested coverage by change type

- Route/API: success, query/path validation, response shape, not-found, and relevant error behavior.
- Catalogue service: empty and non-empty data, active/inactive records, trimmed/case-insensitive search, threshold boundaries, and absent IDs.
- UI: loading, successful results, empty results, API failure, and search updates; add an appropriate test runner before claiming these are automated.
- Configuration/CI: validate workflow syntax and run the jobs in GitHub; assess least privilege and avoid exposing secrets in logs.

## Reporting

Report exact command and outcome. Separate a build from a test, a test pass from coverage, and a configured check from a required branch-protection check. Call out failures, skipped checks, and environment limitations.

