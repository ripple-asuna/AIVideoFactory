import sqlite3
from pathlib import Path

DB_PATH = Path("/www/AIVideoFactory/data/database.db")


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clips (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        filename TEXT UNIQUE,
        source_video TEXT,

        start REAL,
        end REAL,
        duration REAL,

        function TEXT,
        content TEXT,

        score INTEGER,

        status TEXT DEFAULT 'new',

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_database()
    print("✅ Database initialized.")