
from .db import engine, users, courses, lessons, enrollments, create_db
from sqlalchemy import insert

def seed():
    create_db()
    with engine.begin() as conn:
       
        conn.execute(insert(users).prefix_with("OR IGNORE").values(id=1, name="Test User"))
        conn.execute(insert(courses).prefix_with("OR IGNORE").values(id=5, title="Sample Course"))
        conn.execute(insert(lessons).prefix_with("OR IGNORE").values(id=10, course_id=5, title="Intro", position=1))
        conn.execute(insert(lessons).prefix_with("OR IGNORE").values(id=11, course_id=5, title="Basics", position=2))
        conn.execute(insert(enrollments).prefix_with("OR IGNORE").values(id=1, user_id=1, course_id=5))
    print("Seed done.")

if __name__ == "__main__":
    seed()