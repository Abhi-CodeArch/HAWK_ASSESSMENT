

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
from sqlalchemy import select
from app.db import (
    engine,
    users,
    courses,
    lessons,
    enrollments,
    lesson_completions,
    create_tables,
    DB_FILE,
)


create_tables()

print("Using database file:", DB_FILE)

app = FastAPI(title="Course Progress API")



class UserAction(BaseModel):
    user_id: int




@app.get("/")
def read_root():
    return {"status": "ok"}




@app.post("/courses/{course_id}/enroll")
def enroll_user(course_id: int, body: UserAction):
    with engine.begin() as conn:
       
        q = select(enrollments).where(
            (enrollments.c.user_id == body.user_id)
            & (enrollments.c.course_id == course_id)
        )
        exists = conn.execute(q).fetchone()

        if exists:
            return {"status": "already_enrolled"}

       
        conn.execute(
            enrollments.insert().values(
                user_id=body.user_id,
                course_id=course_id
            )
        )

    return {"status": "enrolled"}




@app.post("/courses/{course_id}/lessons/{lesson_id}/complete")
def complete_lesson(course_id: int, lesson_id: int, body: UserAction):

    with engine.begin() as conn:

        lesson_q = select(lessons).where(
            (lessons.c.id == lesson_id)
            & (lessons.c.course_id == course_id)
        )
        lesson_row = conn.execute(lesson_q).fetchone()

        if not lesson_row:
            raise HTTPException(status_code=404, detail="lesson_not_found")

       
        enroll_q = select(enrollments).where(
            (enrollments.c.user_id == body.user_id)
            & (enrollments.c.course_id == course_id)
        )
        enrolled = conn.execute(enroll_q).fetchone()

        if not enrolled:
            raise HTTPException(status_code=403, detail="user_not_enrolled")

      
        comp_q = select(lesson_completions).where(
            (lesson_completions.c.user_id == body.user_id)
            & (lesson_completions.c.lesson_id == lesson_id)
        )
        already = conn.execute(comp_q).fetchone()

        if already:
            return {"status": "already_completed", "lesson_id": lesson_id}

        
        conn.execute(
            lesson_completions.insert().values(
                user_id=body.user_id,
                lesson_id=lesson_id,
                completed_at=datetime.utcnow(),
            )
        )

    return {"status": "completed", "lesson_id": lesson_id}




@app.get("/users/{user_id}/courses/{course_id}/progress")
def get_progress(user_id: int, course_id: int):

    with engine.begin() as conn:

        
        total_lessons = conn.execute(
            select(lessons.c.id).where(lessons.c.course_id == course_id)
        ).fetchall()

        total_count = len(total_lessons)

        if total_count == 0:
            return {"progress": 0}

        lesson_ids = [row[0] for row in total_lessons]

      
        completed = conn.execute(
            select(lesson_completions.c.lesson_id)
            .where(lesson_completions.c.user_id == user_id)
            .where(lesson_completions.c.lesson_id.in_(lesson_ids))
        ).fetchall()

        completed_count = len(completed)

    progress_percent = (completed_count / total_count) * 100

    return {
        "user_id": user_id,
        "course_id": course_id,
        "completed": completed_count,
        "total": total_count,
        "progress": round(progress_percent, 2),
    }