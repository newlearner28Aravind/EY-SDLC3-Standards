# Application architecture

## Current system shape

The portal is a split application with independently run processes:

```text
React 18 + Vite browser client
  frontend/src/App.jsx
       | fetch()
  frontend/src/api.js  --> http://127.0.0.1:8000
       |
FastAPI application
  backend/app/main.py (composition, CORS, routes, HTTP boundary)
       |
  backend/app/services/product_service.py (catalogue operations)
       |
  backend/app/models.py (Pydantic response model and validation)
       |
  _PRODUCTS in-memory list (no persistence)
```

## Backend boundaries

- `backend/app/main.py`: app construction, CORS, route declaration, query/path validation, and mapping missing products to HTTP 404.
- `backend/app/services/product_service.py`: catalogue list, search, lookup, and low-stock operations.
- `backend/app/models.py`: Pydantic `Product` schema; `price` must be positive, `stock_quantity` non-negative.
- `backend/tests/test_products.py`: pytest and FastAPI `TestClient` endpoint tests.

Routes: `GET /health`, `GET /api/products`, `GET /api/products/low-stock`, and `GET /api/products/{product_id}`. Existing behavior includes case-insensitive trimmed name search, active-product filtering in list operations, low-stock comparison `stock_quantity <= threshold`, default threshold `5`, and `404` detail `Product not found`.

## Frontend boundaries

- `frontend/src/api.js`: direct HTTP boundary and API base URL; search parameters are URL-encoded.
- `frontend/src/App.jsx`: search, loading, mounted-state protection, error state, and product table.
- `frontend/src/main.jsx`: mounts the React application.

The frontend currently has a Vite production build and no configured unit/component test runner or lint script.

## Change rules

Keep behavior in its owning layer and reuse current models/helpers. A new database, persistence abstraction, authentication/authorization layer, environment-based API configuration, global error mechanism, or external integration is an architectural change: require a documented need, design/review, migration and security analysis, and tests before implementation.

Update this document when an approved change alters these facts. Treat actual source/configuration as authoritative when it differs from this description.

