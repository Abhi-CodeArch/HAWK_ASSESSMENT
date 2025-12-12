
from .db import create_db, engine, users, courses, lessons, enrollments
from sqlalchemy import insert

def seed():
    create_db()
    with engine.begin() as conn:
      
        conn.execute(insert(users).prefix_with("OR IGNORE").values(id=1, name="Test User"))
        conn.execute(insert(courses).prefix_with("OR IGNORE").values(id=5, title="Sample Course", description="A sample course"))
        conn.execute(insert(lessons).prefix_with("OR IGNORE").values(id=10, course_id=5, title="Intro", position=1))
        conn.execute(insert(lessons).prefix_with("OR IGNORE").values(id=11, course_id=5, title="Basics", position=2))
        conn.execute(insert(enrollments).prefix_with("OR IGNORE").values(id=1, user_id=1, course_id=5))
    print("Seed complete: user_id=1, course_id=5, lessons 10+11, enrollment created.")

if __name__ == "__main__":
    seed()