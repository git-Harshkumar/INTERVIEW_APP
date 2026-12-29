"""
Check the configured database: connection, tables and registered users.

Run from the backend folder:  python check_db.py

Connection details come from DATABASE_URL (backend/.env or the environment),
so this works against local Postgres, Neon or Render without editing anything.
"""
from sqlalchemy import inspect, text

from database import engine


def report_connection() -> None:
    with engine.connect() as conn:
        if engine.dialect.name == "postgresql":
            version = conn.execute(text("SELECT version()")).scalar()
            database = conn.execute(text("SELECT current_database()")).scalar()
            user = conn.execute(text("SELECT current_user")).scalar()
            print("  server   :", version)
            print("  database :", database)
            print("  user     :", user)
            try:
                ssl = conn.execute(
                    text("SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()")
                ).scalar()
                print("  tls      :", "on" if ssl else "off")
            except Exception:  # the view is not readable everywhere
                pass
        else:
            print("  engine   :", engine.dialect.name)
            print("  database :", engine.url.database)


def main() -> None:
    print("Connected.")
    report_connection()

    names = sorted(inspect(engine).get_table_names())
    print(f"\nTables ({len(names)}):")
    if names:
        for name in names:
            print("   -", name)
    else:
        print("   (none yet - run `python init_db.py` or start the backend)")

    if "users" in names:
        with engine.connect() as conn:
            rows = conn.execute(
                text("SELECT id, name, email, created_at FROM users ORDER BY id")
            ).fetchall()
        print(f"\nUsers ({len(rows)}):")
        if rows:
            for row in rows:
                print(f"   ID={row[0]}, Name={row[1]}, Email={row[2]}, Created={row[3]}")
        else:
            print("   (no users registered yet)")


if __name__ == "__main__":
    main()
