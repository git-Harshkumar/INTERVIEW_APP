"""Create any missing tables on the configured database.

Safe to re-run: SQLAlchemy's create_all only issues CREATE TABLE for tables
that do not exist yet. It never alters or drops existing tables, so columns
added to models.py later still need a real migration.

Run from the backend folder:  python init_db.py
"""
import models  # noqa: F401  (importing registers the models on Base.metadata)
from database import Base, engine

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    print("Schema is up to date:", ", ".join(sorted(Base.metadata.tables)))
