import pytest


sqlalchemy = pytest.importorskip("sqlalchemy")


def test_gold_schema_tables_exist():
    from src.database.models import Base

    table_names = set(Base.metadata.tables.keys())
    assert "ctt_master" in table_names
    assert "domain_retail" in table_names
    assert "domain_ports" in table_names
    assert "story_templates" in table_names


def test_session_url_env_var_enforced(monkeypatch):
    monkeypatch.delenv("SCM_BENCH_DB_URL", raising=False)

    from src.database import session as session_mod

    with pytest.raises(RuntimeError) as exc:
        session_mod.get_database_url()
    assert "SCM_BENCH_DB_URL is not set" in str(exc.value)

