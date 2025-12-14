Demo Items Service (FastAPI CRUD)
================================

A minimal microservice providing CRUD APIs for an `Item` resource using FastAPI, SQLAlchemy 2.0, and SQLite. OpenAPI docs are generated automatically.

Features
- FastAPI with automatic OpenAPI/Swagger UI at `/docs` and ReDoc at `/redoc`
- SQLite database (file `app.db` in project root)
- SQLAlchemy 2.0 ORM models
- CRUD endpoints: create, list, get, update, patch, delete
- Simple health check at `/health`

Requirements
- Python 3.11+

Setup
```
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
```

Run (development)
```
python -m uvicorn app.main:app --reload
```

The service will be available at: `http://127.0.0.1:8000`

- OpenAPI/Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
- Health: `http://127.0.0.1:8000/health`

API Overview
Resource: `Item`

Model fields:
- `id` (int, read-only)
- `name` (str, required)
- `description` (str, optional)
- `price_cents` (int, default 0)
- `is_active` (bool, default true)
- `created_at` (datetime, read-only)
- `updated_at` (datetime, read-only)

Endpoints
- POST `/items` — Create item
- GET `/items` — List items (query: `skip`, `limit`)
- GET `/items/{id}` — Get item by id
- PUT `/items/{id}` — Replace item
- PATCH `/items/{id}` — Partially update item
- DELETE `/items/{id}` — Delete item

Example requests
Create:
```
curl -X POST http://127.0.0.1:8000/items \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Sample",
    "description": "Example item",
    "price_cents": 999,
    "is_active": true
  }'
```

List:
```
curl http://127.0.0.1:8000/items?skip=0&limit=10
```

Get by id:
```
curl http://127.0.0.1:8000/items/1
```

Update (PUT):
```
curl -X PUT http://127.0.0.1:8000/items/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated",
    "description": "Updated desc",
    "price_cents": 1299,
    "is_active": true
  }'
```

Patch:
```
curl -X PATCH http://127.0.0.1:8000/items/1 \
  -H "Content-Type: application/json" \
  -d '{
    "price_cents": 1499
  }'
```

Delete:
```
curl -X DELETE http://127.0.0.1:8000/items/1 -i
```

Notes
- The database file `app.db` is created automatically on first run. To reset, stop the app and delete `app.db`.
- For production, consider using Alembic for migrations and a production-grade database.
