from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

load_dotenv()

# Fallback to SQLite if DATABASE_URL is not set.
# Everything about the Postgres server (host, port, database, user, password,
# sslmode) comes from this one environment variable; nothing is hardcoded here.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./interview.db")

# Render provides 'postgres://' but SQLAlchemy requires 'postgresql://'
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)


def _ensure_sslmode(url: str) -> str:
    """Ask libpq for TLS on any Postgres URL that does not request it already.

    The driver is psycopg2, which passes URL query parameters straight to
    libpq, so `sslmode` in the URL is the right place for it and no
    connect_args are needed. An explicit sslmode (e.g. verify-full) is kept.
    """
    if not url.startswith("postgresql"):
        return url
    parts = urlsplit(url)
    query = dict(parse_qsl(parts.query))
    if "sslmode" not in query:
        query["sslmode"] = "require"
    return urlunsplit(parts._replace(query=urlencode(query)))


def _redact(url: str) -> str:
    """Hide the password before the URL is printed anywhere (Render logs)."""
    parts = urlsplit(url)
    if not parts.password:
        return url
    netloc = f"{parts.username}:***@{parts.hostname}"
    if parts.port:
        netloc += f":{parts.port}"
    return urlunsplit(parts._replace(netloc=netloc))


DATABASE_URL = _ensure_sslmode(DATABASE_URL)

print("DATABASE_URL =", _redact(DATABASE_URL))

if DATABASE_URL.startswith("sqlite"):
    # SQLite requires different connect_args for multithreading
    engine = create_engine(
        DATABASE_URL, connect_args={"check_same_thread": False}
    )
else:
    # Managed Postgres (Neon, Render) sits behind a transaction-mode pooler
    # that closes idle connections and lives at the end of a network hop, so:
    #   - pool_pre_ping checks a pooled connection before handing it out
    #     instead of failing on the first query after an idle period
    #   - pool_recycle retires connections older than 5 minutes
    #   - a small pool keeps the app well under the provider's connection cap
    # psycopg2 never issues server-side PREPAREd statements (it interpolates
    # parameters on the client), so there is nothing to disable for the pooler.
    engine = create_engine(
        DATABASE_URL,
        pool_pre_ping=True,
        pool_recycle=300,
        pool_size=5,
        max_overflow=5,
        connect_args={"connect_timeout": 10},
    )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
