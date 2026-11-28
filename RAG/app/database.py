from __future__ import annotations

import os
from typing import Generator

# Avoid OpenBLAS thread allocation issues on some Windows setups.
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import psycopg2
from pgvector.psycopg2 import register_vector
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session, declarative_base, sessionmaker

from app.config import get_settings

engine = create_engine(
    get_settings().DATABASE_URL,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,
)


@event.listens_for(engine, "connect")
def _register_pgvector(dbapi_connection, _connection_record) -> None:  # pragma: no cover
    # The `vector` type exists only after `CREATE EXTENSION vector`.
    # Allow DB connections to work even before initial setup.
    try:
        register_vector(dbapi_connection)
    except psycopg2.ProgrammingError as exc:
        if "vector type not found" in str(exc):
            return
        raise


SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()


def get_session() -> Generator[Session, None, None]:
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
