---
name: "Reliance Digital Architecture"
description: "Apply the established split FastAPI and React architecture."
applyTo: "backend/**/*.py,frontend/src/**/*.{js,jsx}"
---

# Architecture boundaries

- Keep API composition and thin route handlers in `backend/app/main.py`.
- Keep catalogue behavior in `backend/app/services/product_service.py`; preserve the in-memory data-store boundary unless an approved feature explicitly requires a different store.
- Keep API response models and validation in `backend/app/models.py`. Product endpoints should continue to use Pydantic response models.
- Keep frontend network calls in `frontend/src/api.js`; keep product search, loading, error, and rendering state in `frontend/src/App.jsx`.
- Keep backend and frontend as separate applications. Do not introduce server-side rendering, a new API client layer, or cross-layer imports without a requirement.
- Preserve existing route and behavior contracts: `/health`, `/api/products`, `/api/products/low-stock`, and `/api/products/{product_id}`; unknown products return HTTP 404 with `Product not found`.
- Catalogue listing and low-stock filtering exclude inactive products. Name search trims whitespace and is case-insensitive. Low-stock uses `stock_quantity <= threshold`, with default threshold `5` and non-negative route validation.
- Explain and obtain review for architectural exceptions. Update the architecture documentation when an approved change alters these facts.

