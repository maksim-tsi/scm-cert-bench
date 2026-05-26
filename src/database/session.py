from __future__ import annotations

import os
from contextlib import contextmanager
from typing import Iterator, Optional

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from .models import Base


def get_database_url() -> str:
    """Return the SCM benchmark DB URL from environment.

    Security note: We intentionally use `SCM_BENCH_DB_URL` (not YAAM) to
    isolate benchmark data from agent-memory infrastructure.
    """

    raw = os.getenv("SCM_BENCH_DB_URL")
    if not raw:
        raise RuntimeError(
            "SCM_BENCH_DB_URL is not set. Use an isolated PostgreSQL URL "
            "for the SCM-Cert-Bench Gold layer."
        )

    # psycopg v3 driver normalization for convenience with task doc examples.
    if raw.startswith("postgresql://"):
        return "postgresql+psycopg://" + raw.removeprefix("postgresql://")
    return raw


_engine: Optional[Engine] = None
_SessionLocal: Optional[sessionmaker[Session]] = None


def get_engine() -> Engine:
    global _engine, _SessionLocal
    if _engine is None:
        _engine = create_engine(get_database_url(), pool_pre_ping=True)
        _SessionLocal = sessionmaker(bind=_engine, expire_on_commit=False)
    return _engine


def get_sessionmaker() -> sessionmaker[Session]:
    global _SessionLocal
    get_engine()
    assert _SessionLocal is not None
    return _SessionLocal


@contextmanager
def get_session() -> Iterator[Session]:
    session = get_sessionmaker()()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def init_db() -> None:
    """Create all tables for the SCM benchmark database."""

    engine = get_engine()
    Base.metadata.create_all(engine)
