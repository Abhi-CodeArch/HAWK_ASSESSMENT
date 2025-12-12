
from app.db import DB_FILE, engine, metadata
import sqlite3, os

print("DB_FILE:", DB_FILE)
print("EXISTS:", os.path.exists(DB_FILE))
print("Using engine:", engine)

conn = sqlite3.connect(DB_FILE)
cur = conn.cursor()

def show_table(name):
    try:
        rows = cur.execute(f"SELECT * FROM {name}").fetchall()
        print(f"TABLE {name} -> {len(rows)} rows")
        for r in rows:
            print(r)
    except Exception as e:
        print(f"TABLE {name} -> ERROR:", e)


for t in ("users","courses","lessons","enrollments","lesson_completions","ratings"):
    show_table(t)

conn.close()