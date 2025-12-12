
from app.db import DB_FILE
import sqlite3

conn = sqlite3.connect(DB_FILE)
cur = conn.cursor()

print("Ratings:")
rows = cur.execute("SELECT id, user_id, course_id, rating, review FROM ratings").fetchall()
print(rows)

print("\nEnrollments:")
rows2 = cur.execute("SELECT id, user_id, course_id FROM enrollments").fetchall()
print(rows2)

conn.close()