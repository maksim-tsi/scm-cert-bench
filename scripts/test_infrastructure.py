#!/usr/bin/env python3
"""Infrastructure connectivity checks for SCM-Cert-Bench.

This script validates PostgreSQL connectivity against a remote host using
configuration from .env / environment variables.
"""

from __future__ import annotations

import argparse
import importlib
import os
import socket
import sys
from typing import List, Tuple

from dotenv import load_dotenv
from sqlalchemy.engine.url import URL, make_url

GREEN = "\033[0;32m"
RED = "\033[0;31m"
YELLOW = "\033[1;33m"
NC = "\033[0m"

EXPECTED_GOLD_TABLES = {
    "ctt_master",
    "domain_retail",
    "domain_ports",
    "story_templates",
}


def _normalize_db_url(raw: str) -> str:
    raw = raw.strip()
    if raw.startswith("postgresql://"):
        return "postgresql+psycopg://" + raw.removeprefix("postgresql://")
    return raw


def _to_psycopg_dsn(db_url: str) -> str:
    if db_url.startswith("postgresql+psycopg://"):
        return "postgresql://" + db_url.removeprefix("postgresql+psycopg://")
    return db_url


def _build_db_url_from_parts() -> str:
    host = (os.getenv("POSTGRES_HOST") or os.getenv("DATA_NODE_IP") or "").strip()
    port_raw = (os.getenv("POSTGRES_PORT") or "5432").strip()
    user = (os.getenv("POSTGRES_USER") or "").strip()
    password = (os.getenv("POSTGRES_PASSWORD") or "").strip()
    database = (os.getenv("POSTGRES_DB") or "").strip()

    missing = []
    if not host:
        missing.append("POSTGRES_HOST or DATA_NODE_IP")
    if not user:
        missing.append("POSTGRES_USER")
    if not password:
        missing.append("POSTGRES_PASSWORD")
    if not database:
        missing.append("POSTGRES_DB")

    if missing:
        raise RuntimeError(
            "Missing env vars for fallback DB URL build: " + ", ".join(missing)
        )

    try:
        port = int(port_raw)
    except ValueError as exc:
        raise RuntimeError(f"Invalid POSTGRES_PORT value: {port_raw}") from exc

    url = URL.create(
        drivername="postgresql+psycopg",
        username=user,
        password=password,
        host=host,
        port=port,
        database=database,
    )
    return url.render_as_string(hide_password=False)


def resolve_db_url() -> str:
    raw = (os.getenv("SCM_BENCH_DB_URL") or "").strip()
    if raw:
        return _normalize_db_url(raw)
    return _build_db_url_from_parts()


def resolve_host_port(db_url: str) -> Tuple[str, int]:
    parsed = make_url(db_url)
    host = parsed.host or (os.getenv("POSTGRES_HOST") or os.getenv("DATA_NODE_IP") or "").strip()
    port = parsed.port or int((os.getenv("POSTGRES_PORT") or "5432").strip())
    if not host:
        raise RuntimeError("Could not resolve PostgreSQL host from DB URL or env")
    return host, port


def print_status(ok: bool, success_msg: str, fail_msg: str) -> None:
    if ok:
        print(f"{GREEN}{success_msg}{NC}")
    else:
        print(f"{RED}{fail_msg}{NC}")


def check_tcp_reachability(host: str, port: int, timeout_s: float) -> Tuple[bool, str]:
    try:
        with socket.create_connection((host, port), timeout=timeout_s):
            return True, "reachable"
    except OSError as exc:
        return False, str(exc)


def _load_psycopg_module():
    try:
        return importlib.import_module("psycopg")
    except ModuleNotFoundError as exc:
        raise RuntimeError(
            "psycopg is not installed in the active environment. "
            "Install dependencies with: ./venv/bin/pip install -r requirements.txt"
        ) from exc


def check_isolation(db_url: str) -> Tuple[bool, str]:
    yaam_url = (os.getenv("YAAM_DB_URL") or "").strip()
    if yaam_url and _normalize_db_url(yaam_url) == db_url:
        return False, "SCM_BENCH_DB_URL must not match YAAM_DB_URL"

    db_name = (make_url(db_url).database or "").lower()
    if "yaam" in db_name or "memory" in db_name:
        return (
            False,
            f"database name '{make_url(db_url).database}' appears to be agent-memory",
        )

    return True, "isolation check passed"


def check_db_auth(psycopg_dsn: str, timeout_s: float) -> Tuple[bool, str]:
    try:
        psycopg = _load_psycopg_module()
        with psycopg.connect(psycopg_dsn, connect_timeout=max(1, int(timeout_s))):
            return True, "authenticated"
    except Exception as exc:
        return False, f"{type(exc).__name__}: {exc}"


def check_sql_probe(psycopg_dsn: str, timeout_s: float) -> Tuple[bool, str]:
    try:
        psycopg = _load_psycopg_module()
        with psycopg.connect(psycopg_dsn, connect_timeout=max(1, int(timeout_s))) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
                row = cur.fetchone()
                if row and row[0] == 1:
                    return True, "SELECT 1 returned 1"
                return False, f"unexpected probe result: {row}"
    except Exception as exc:
        return False, f"{type(exc).__name__}: {exc}"


def check_gold_schema(psycopg_dsn: str, timeout_s: float) -> Tuple[bool, str]:
    try:
        psycopg = _load_psycopg_module()
        with psycopg.connect(psycopg_dsn, connect_timeout=max(1, int(timeout_s))) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT table_name
                    FROM information_schema.tables
                    WHERE table_schema = 'public'
                    """
                )
                found = {row[0] for row in cur.fetchall()}
    except Exception as exc:
        return False, f"{type(exc).__name__}: {exc}"

    if not found:
        return False, "no tables found in public schema"

    missing = sorted(EXPECTED_GOLD_TABLES - found)
    if missing:
        return False, "missing expected tables: " + ", ".join(missing)

    return True, "expected Gold-layer tables found"


def _dsn_with_database(psycopg_dsn: str, database: str) -> str:
    parsed = make_url(psycopg_dsn)
    rebuilt = URL.create(
        drivername=parsed.drivername,
        username=parsed.username,
        password=parsed.password,
        host=parsed.host,
        port=parsed.port,
        database=database,
        query=parsed.query,
    )
    return rebuilt.render_as_string(hide_password=False)


def list_databases(psycopg_dsn: str, timeout_s: float, maintenance_db: str) -> Tuple[bool, str, List[str]]:
    try:
        psycopg = _load_psycopg_module()
        dsn = _dsn_with_database(psycopg_dsn, maintenance_db)
        with psycopg.connect(dsn, connect_timeout=max(1, int(timeout_s))) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    SELECT datname
                    FROM pg_database
                    WHERE datistemplate = false
                    ORDER BY datname
                    """
                )
                names = [row[0] for row in cur.fetchall()]
                return True, f"listed {len(names)} database(s)", names
    except Exception as exc:
        return False, f"{type(exc).__name__}: {exc}", []


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run PostgreSQL infrastructure checks for SCM-Cert-Bench."
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=5.0,
        help="Timeout in seconds for TCP and DB checks (default: 5).",
    )
    parser.add_argument(
        "--skip-auth",
        action="store_true",
        help="Skip database authentication check.",
    )
    parser.add_argument(
        "--skip-sql",
        action="store_true",
        help="Skip SQL probe check (SELECT 1).",
    )
    parser.add_argument(
        "--check-schema",
        action="store_true",
        help="Check expected Gold-layer tables in public schema.",
    )
    parser.add_argument(
        "--no-isolation-check",
        action="store_true",
        help="Disable DB isolation check against agent-memory patterns.",
    )
    parser.add_argument(
        "--list-databases",
        action="store_true",
        help="List visible PostgreSQL databases via a maintenance DB connection.",
    )
    parser.add_argument(
        "--maintenance-db",
        default="postgres",
        help="Database to connect to for --list-databases (default: postgres).",
    )
    return parser


def main() -> int:
    load_dotenv()
    args = build_parser().parse_args()

    failed = 0

    print("=" * 72)
    print("SCM-Cert-Bench Infrastructure Connectivity Test")
    print("Target: PostgreSQL on a remote machine")
    print("=" * 72)

    try:
        db_url = resolve_db_url()
        host, port = resolve_host_port(db_url)
    except Exception as exc:
        print(f"{RED}Configuration error: {type(exc).__name__}: {exc}{NC}")
        return 1

    safe_url = make_url(db_url).render_as_string(hide_password=True)
    print(f"Using DB target: {safe_url}")

    if not args.no_isolation_check:
        print("Checking DB isolation policy... ", end="")
        ok, detail = check_isolation(db_url)
        print_status(ok, "OK", "FAIL")
        if not ok:
            print(f"  Detail: {detail}")
            failed += 1

    print(f"PostgreSQL ({host}:{port})... ", end="")
    tcp_ok, tcp_detail = check_tcp_reachability(host, port, args.timeout)
    print_status(tcp_ok, "Reachable", "Unreachable")
    if not tcp_ok:
        print(f"  Detail: {tcp_detail}")
        failed += 1

    auth_ok = False
    psycopg_dsn = _to_psycopg_dsn(db_url)

    if not args.skip_auth:
        if tcp_ok:
            print("PostgreSQL auth check... ", end="")
            auth_ok, auth_detail = check_db_auth(psycopg_dsn, args.timeout)
            print_status(auth_ok, "OK", "FAIL")
            if not auth_ok:
                print(f"  Detail: {auth_detail}")
                failed += 1
        else:
            print(f"{YELLOW}PostgreSQL auth check... Skipped (TCP unreachable){NC}")
    else:
        print(f"{YELLOW}PostgreSQL auth check... Skipped (--skip-auth){NC}")

    sql_ok = False
    if not args.skip_sql:
        if tcp_ok and (auth_ok or args.skip_auth):
            print("PostgreSQL SQL probe (SELECT 1)... ", end="")
            sql_ok, sql_detail = check_sql_probe(psycopg_dsn, args.timeout)
            print_status(sql_ok, "OK", "FAIL")
            if not sql_ok:
                print(f"  Detail: {sql_detail}")
                failed += 1
        else:
            print(f"{YELLOW}PostgreSQL SQL probe... Skipped (auth failed or skipped path){NC}")
    else:
        print(f"{YELLOW}PostgreSQL SQL probe... Skipped (--skip-sql){NC}")

    if args.check_schema:
        if tcp_ok and (auth_ok or args.skip_auth) and (sql_ok or args.skip_sql):
            print("PostgreSQL schema check... ", end="")
            schema_ok, schema_detail = check_gold_schema(psycopg_dsn, args.timeout)
            print_status(schema_ok, "OK", "FAIL")
            if not schema_ok:
                print(f"  Detail: {schema_detail}")
                failed += 1
        else:
            print(f"{YELLOW}PostgreSQL schema check... Skipped (dependencies not met){NC}")

    if args.list_databases:
        if tcp_ok:
            print(f"PostgreSQL database list ({args.maintenance_db})... ", end="")
            list_ok, list_detail, db_names = list_databases(
                psycopg_dsn,
                args.timeout,
                args.maintenance_db,
            )
            print_status(list_ok, "OK", "FAIL")
            if list_ok:
                for db_name in db_names:
                    print(f"  - {db_name}")
            else:
                print(f"  Detail: {list_detail}")
                failed += 1
        else:
            print(f"{YELLOW}PostgreSQL database list... Skipped (TCP unreachable){NC}")

    print("-" * 72)
    if failed:
        print(f"{RED}Infrastructure test completed with {failed} failure(s).{NC}")
        return 1

    print(f"{GREEN}Infrastructure test completed successfully.{NC}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print(f"\n{YELLOW}Interrupted by user.{NC}")
        sys.exit(130)
    except Exception as exc:
        print(f"\n{RED}Fatal error: {type(exc).__name__}: {exc}{NC}")
        sys.exit(1)
