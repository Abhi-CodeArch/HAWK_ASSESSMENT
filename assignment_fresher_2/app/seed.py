
from app.db import engine, users, courses, enrollments, create_tables

create_tables()
with engine.begin() as conn:
   
    conn.execute(users.insert().prefix_with("OR IGNORE").values(id=1, name="Test User"))
    conn.execute(courses.insert().prefix_with("OR IGNORE").values(id=5, title="Demo Course"))
    conn.execute(enrollments.insert().prefix_with("OR IGNORE").values(user_id=1, course_id=5))

print("Seed complete: user=1, course=5 (enrolled)")