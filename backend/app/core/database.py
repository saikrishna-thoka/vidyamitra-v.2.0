"""
Database configuration and session management.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from .config import settings
from contextlib import contextmanager
import psycopg2
from psycopg2 import pool
from psycopg2.extras import RealDictCursor

# Create engine
engine = create_engine(
    settings.DATABASE_URL,
    echo=False,  # Set to True for SQL debugging
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
)

# Create session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# Base class for models
Base = declarative_base()


def get_db():
    """Dependency for getting database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --- psycopg2 connection pool helpers ---
# These helpers allow using plain psycopg2 connections (not SQLAlchemy ORM).
# The pool is created lazily via `init_pg_pool()` and you can use the
# `get_pg_conn()` / `get_pg_cursor()` context managers to obtain connections
# or cursors in routers/services that want raw SQL access.

_PG_POOL: pool.ThreadedConnectionPool | None = None


def init_pg_pool(minconn: int = 1, maxconn: int = 10) -> None:
    """Initialize the psycopg2 threaded connection pool if not already.

    `settings.DATABASE_URL` may be a libpq-style URL (postgresql://...).
    psycopg2 accepts that as a DSN string.
    """
    global _PG_POOL
    if _PG_POOL is None:
        _PG_POOL = psycopg2.pool.ThreadedConnectionPool(minconn, maxconn, settings.DATABASE_URL)


@contextmanager
def get_pg_conn():
    """Context manager that yields a raw psycopg2 connection from the pool.

    Usage:
        with get_pg_conn() as conn:
            cur = conn.cursor()
            cur.execute(...)
            conn.commit()
    """
    if _PG_POOL is None:
        init_pg_pool()
    conn = _PG_POOL.getconn()
    try:
        yield conn
    finally:
        try:
            _PG_POOL.putconn(conn)
        except Exception:
            # if pool is closed or connection invalid, close connection
            try:
                conn.close()
            except Exception:
                pass


@contextmanager
def get_pg_cursor(dict_cursor: bool = True):
    """Context manager that yields a cursor. Commits on exit if no exception.

    If `dict_cursor` is True, yields a `RealDictCursor` (rows as dicts).
    """
    with get_pg_conn() as conn:
        cur_factory = RealDictCursor if dict_cursor else None
        cur = conn.cursor(cursor_factory=cur_factory)
        try:
            yield cur
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            try:
                cur.close()
            except Exception:
                pass


def close_pg_pool():
    """Close and discard the connection pool."""
    global _PG_POOL
    if _PG_POOL is not None:
        try:
            _PG_POOL.closeall()
        finally:
            _PG_POOL = None
