

from app.db import DB_FILE
import sqlite3

print("Using DB:", DB_FILE)

conn = sqlite3.connect(DB_FILE)
cur = conn.cursor()


cur.execute("INSERT OR IGNORE INTO users(id,name) VALUES(1,'Test User')")
cur.execute("INSERT OR IGNORE INTO courses(id,title) VALUES(5,'Test Course')")
cur.execute("INSERT OR IGNORE INTO lessons(id,course_id,title,position) VALUES(10,5,'L1',1)")

cur.execute("INSERT OR IGNORE INTO enrollments(id,user_id,course_id) VALUES(NULL,1,5)")

conn.commit()

print("AFTER INSERT:", cur.execute("SELECT * FROM enrollments").fetchall())

conn.close()