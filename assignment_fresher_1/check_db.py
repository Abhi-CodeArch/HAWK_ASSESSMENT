import sqlite3

conn = sqlite3.connect("test.db") 
c = conn.cursor()

print("Enrollments:", c.execute("SELECT * FROM enrollments").fetchall())
print("Lesson completions:", c.execute("SELECT * FROM lesson_completions").fetchall())