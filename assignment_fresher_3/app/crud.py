
from datetime import datetime
from sqlalchemy import select, insert, and_
from .db import engine, users, courses, lessons, enrollments, lesson_completions

def get_course_lessons(course_id: int):
    with engine.begin() as conn:
        q = select(lessons.c.id, lessons.c.title, lessons.c.position).where(lessons.c.course_id == course_id).order_by(lessons.c.position)
        rows = conn.execute(q).fetchall()
        return [{"id": r[0], "title": r[1], "position": r[2]} for r in rows]

def add_lesson_to_course(course_id: int, title: str, position: int):
    with engine.begin() as conn:
       
        found = conn.execute(select(courses.c.id).where(courses.c.id == course_id)).fetchone()
        if not found:
            raise ValueError("Course not found")
        res = conn.execute(insert(lessons).values(course_id=course_id, title=title, position=position))
        new_id = res.inserted_primary_key[0]
        return {"id": new_id, "course_id": course_id, "title": title, "position": position}

def complete_lesson(lesson_id: int, user_id: int):
    with engine.begin() as conn:
        
        lesson = conn.execute(select(lessons.c.course_id).where(lessons.c.id == lesson_id)).fetchone()
        if not lesson:
            raise ValueError("Lesson not found")
        course_id = lesson[0]
       
        enrolled = conn.execute(
            select(enrollments.c.id).where(and_(enrollments.c.user_id == user_id, enrollments.c.course_id == course_id))
        ).fetchone()
        if not enrolled:
            raise PermissionError("User not enrolled in course")
       
        existing = conn.execute(
            select(lesson_completions.c.id).where(and_(lesson_completions.c.user_id == user_id, lesson_completions.c.lesson_id == lesson_id))
        ).fetchone()
        if existing:
            return {"message": "already_completed"}
        conn.execute(insert(lesson_completions).values(user_id=user_id, lesson_id=lesson_id, completed_at=datetime.utcnow()))
        return {"message": "completed"}

def get_progress(user_id: int, course_id: int):
    with engine.begin() as conn:
        total_rows = conn.execute(select(lessons.c.id).where(lessons.c.course_id == course_id)).fetchall()
        total_count = len(total_rows)
        if total_count == 0:
            return {"user_id": user_id, "course_id": course_id, "completed": 0, "total": 0, "progress": 0.0}
        lesson_ids = [r[0] for r in total_rows]
        completed_rows = conn.execute(
            select(lesson_completions.c.lesson_id).where(
                and_(lesson_completions.c.user_id == user_id, lesson_completions.c.lesson_id.in_(lesson_ids))
            )
        ).fetchall()
        completed_count = len(completed_rows)
        progress_percent = (completed_count / total_count) * 100.0
        return {"user_id": user_id, "course_id": course_id, "completed": completed_count, "total": total_count, "progress": round(progress_percent, 2)}