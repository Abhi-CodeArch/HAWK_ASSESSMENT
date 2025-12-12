
from .db import DB_FILE, engine
from sqlalchemy import text

def show():
    print("DB_FILE:", DB_FILE)
    with engine.begin() as conn:
        for t in ["users","courses","lessons","enrollments","lesson_completions","ratings"]:
            try:
                rows = conn.execute(text(f"SELECT * FROM {t}")).fetchall()
                print(f"TABLE {t} -> {len(rows)} rows")
                for r in rows:
                    print(r)
            except Exception as e:
                print(f"TABLE {t} -> ERROR: {e}")

if __name__ == "__main__":
    show()