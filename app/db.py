import sqlite3
from pathlib import Path
from flask import current_app, g

BASE_DIR = Path(__file__).resolve().parent.parent


def get_db():
    if "db" not in g:
        db_path = Path(current_app.config["DATABASE_PATH"])
        if not db_path.is_absolute():
            db_path = BASE_DIR / db_path
        db_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        g.db = conn
    return g.db


def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(app):
    app.teardown_appcontext(close_db)
    with app.app_context():
        conn = get_db()
        for sql_file in (
            "sql/schema.sql",
            "sql/seed.sql",
            "sql/schema_bgcreation.sql",
            "sql/seed_bgcreation.sql",
        ):
            path = BASE_DIR / sql_file
            if path.exists():
                conn.executescript(path.read_text(encoding="utf-8"))
        conn.commit()