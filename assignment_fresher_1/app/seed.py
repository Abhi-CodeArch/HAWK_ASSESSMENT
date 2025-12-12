
from app.db import engine, users, courses, lessons

conn = engine.connect()


try:
    conn.execute(users.insert().values(id=1, name="Test User"))
except:
    pass


try:
    conn.execute(courses.insert().values(id=5, title="Demo Course"))
except:
    pass


try:
    conn.execute(lessons.insert().values(id=10, course_id=5, title="Intro", position=1))
    conn.execute(lessons.insert().values(id=11, course_id=5, title="Setup", position=2))
except:
    pass

print("Seed completed.")