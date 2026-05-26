# `src/` — Project Source Code

This directory contains Python source code that is not part of the benchmark data assets.

Key subpackages:
- `src/database/`: SQLAlchemy ORM models + session helpers for the **SCM benchmark PostgreSQL database** (Gold layer).

Security / isolation:
- Database connections for benchmark generation must use `SCM_BENCH_DB_URL` (not any YAAM/agent-memory DB URL).

