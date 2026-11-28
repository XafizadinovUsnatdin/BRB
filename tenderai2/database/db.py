import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError
from sqlalchemy.engine import URL, make_url


ENV_FILE = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(ENV_FILE)


def clean(value: str | None) -> str | None:
    if value is None:
        return None
    return value.strip().strip("\ufeff").replace("\u00a0", "").replace("\u200b", "")


def normalize_drivername(drivername: str) -> str:
    if drivername in {"postgresql", "postgresql+psycopg2"}:
        return "postgresql+psycopg"
    return drivername


def build_database_url() -> URL:
    raw_url = clean(os.getenv("TENDER_ARCHIVE_DATABASE_URL"))
    if raw_url:
        parsed = make_url(raw_url)
        return URL.create(
            drivername=normalize_drivername(parsed.drivername),
            username=clean(parsed.username),
            password=clean(parsed.password),
            host=clean(parsed.host),
            port=parsed.port,
            database=clean(parsed.database),
            query=parsed.query,
        )

    db_user = clean(os.getenv("POSTGRES_USER"))
    db_pass = clean(os.getenv("POSTGRES_PASSWORD"))
    db_host = clean(os.getenv("POSTGRES_HOST")) or "127.0.0.1"
    db_port = clean(os.getenv("POSTGRES_PORT")) or "5432"
    db_name = clean(os.getenv("POSTGRES_DB"))

    missing = [
        key
        for key, value in {
            "POSTGRES_USER": db_user,
            "POSTGRES_PASSWORD": db_pass,
            "POSTGRES_DB": db_name,
        }.items()
        if not value
    ]
    if missing:
        missing_list = ", ".join(missing)
        raise RuntimeError(f"Missing database settings: {missing_list}")

    return URL.create(
        drivername="postgresql+psycopg",
        username=db_user,
        password=db_pass,
        host=db_host,
        port=int(db_port),
        database=db_name,
    )


DATABASE_URL = build_database_url()

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    future=True,
)


def open_connection():
    try:
        return engine.connect()
    except OperationalError as exc:
        user = DATABASE_URL.username or "<missing-user>"
        database = DATABASE_URL.database or "<missing-db>"
        host = DATABASE_URL.host or "127.0.0.1"
        port = DATABASE_URL.port or 5432
        raise RuntimeError(
            f"PostgreSQL connection failed for user '{user}' to database "
            f"'{database}' on {host}:{port}. Check that the role exists, "
            "the password is correct, and the database exists."
        ) from exc
