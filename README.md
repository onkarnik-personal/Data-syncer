# Data Syncer

A FastAPI service that fetches product data from [DummyJSON](https://dummyjson.com/products) and syncs products and related data into PostgreSQL. It uses SQLAlchemy's async APIs and PostgreSQL upserts.

## Requirements

- Python 3.14 or later
- [uv](https://docs.astral.sh/uv/)
- Docker with Docker Compose

## Run locally

1. Create a `.env` file in the project root:

   ```env
   DATABASE_URL=postgresql+psycopg://user:password@127.0.0.1:5432/catalog_db
   ```

2. Install the Python dependencies:

   ```powershell
   uv sync
   ```

3. Start PostgreSQL and pgAdmin:

   ```powershell
   docker compose up -d
   ```

4. Start the API:

   ```powershell
   uv run fastapi dev
   ```

The API is available at `http://127.0.0.1:8000`. Open `http://127.0.0.1:8000/docs` for interactive API docs. On startup, SQLAlchemy creates any missing tables from the models.

pgAdmin is available at `http://127.0.0.1:5050` with the configured login `admin@admin.com` / `admin123`. To connect it to the database container, use host `db`, port `5432`, database `catalog_db`, username `user`, and password `password`.

## API routes

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/data?skip=0&limit=10` | Fetch a page of products from DummyJSON without saving it. |
| `POST` | `/sync?count=100` | Fetch up to `count` products in batches and sync them to PostgreSQL. |
| `GET` | `/health/db` | Check the database connection. |

`count` is required for `/sync` and must be zero or greater. The service processes products in batches of 20. Product records are upserted by their DummyJSON platform ID; metadata is upserted, while each sync replaces the fetched products' image, review, and tag rows. Batch outcomes are recorded in `batch_metadata`.

> **Development behavior:** `sync_products_db()` currently has a 30% chance of raising a simulated batch failure. This is useful for exercising batch error logging; remove that block before relying on syncs for normal operation.

## Database tables

- `products` — product details and dimensions
- `product_tags` — product tags
- `images` — product image URLs
- `reviews` — product reviews
- `metadata` — barcode and QR code data
- `batch_metadata` — per-batch sync status and error text

## Reset the local database

To delete the PostgreSQL data volume and recreate an empty database:

```powershell
docker compose down -v
docker compose up -d
```

This permanently deletes the data stored in the Compose volume. When the API starts again, it recreates the tables.
