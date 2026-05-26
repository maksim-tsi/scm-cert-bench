# `src/database/` — Gold Layer (PostgreSQL) ORM

This package defines the SQLAlchemy ORM models and connection/session helpers for the SCM benchmark database (Gold layer).

## Environment Variable

- `SCM_BENCH_DB_URL` (required)
  - Use a PostgreSQL SQLAlchemy URL with the psycopg driver.
  - Convenience: if you set a plain PostgreSQL URL, `src/database/session.py` normalizes it to the psycopg driver form.

Security note: this benchmark DB must remain isolated from any YAAM / agent-memory databases to prevent train-on-test contamination.

## Bootstrap Tables

After installing dependencies, you can initialize tables with:

```bash
./venv/bin/python -c "from src.database.session import init_db; init_db()"
```
