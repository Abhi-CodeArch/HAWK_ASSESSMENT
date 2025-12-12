
from datetime import datetime
from sqlalchemy import select, insert, and_, func
from .db import engine, users, courses, lessons, enrollments, lesson_completions, ratings

def get_course(course_id: int):
    with engine.begin() as conn:
        return conn.execute(select(courses).where(courses.c.id == course_id)).fetchone()

def get_user(user_id: int):
    with engine.begin() as conn:
        return conn.execute(select(users).where(users.c.id == user_id)).fetchone()

def enroll_user(course_id: int, user_id: int):
    with engine.begin() as conn:
       
        if not conn.execute(select(courses.c.id).where(courses.c.id == course_id)).fetchone():
            raise ValueError("Course not found")
        if not conn.execute(select(users.c.id).where(users.c.id == user_id)).fetchone():
            raise ValueError("User not found")
       
        res = conn.execute(insert(enrollments).prefix_with("OR IGNORE").values(user_id=user_id, course_id=course_id))
      
        row = conn.execute(select(enrollments).where(
            and_(enrollments.c.user_id == user_id, enrollments.c.course_id == course_id)
        )).fetchone()
        return {"id": row.id, "user_id": row.user_id, "course_id": row.course_id}


def get_course_lessons(course_id: int):
    with engine.begin() as conn:
        rows = conn.execute(
            select(lessons.c.id, lessons.c.title, lessons.c.position)
            .where(lessons.c.course_id == course_id)
            .order_by(lessons.c.position)
        ).fetchall()
        return [{"id": r[0], "title": r[1], "position": r[2]} for r in rows]

def add_lesson_to_course(course_id: int, title: str, position: int):
    with engine.begin() as conn:
        if not conn.execute(select(courses.c.id).where(courses.c.id == course_id)).fetchone():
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
        
        conn.execute(insert(lesson_completions).prefix_with("OR IGNORE").values(
            user_id=user_id, lesson_id=lesson_id, completed_at=datetime.utcnow()
        ))
        return {"message": "completed"}


def get_progress(user_id: int, course_id: int):
    with engine.begin() as conn:
        total = conn.execute(select(lessons.c.id).where(lessons.c.course_id == course_id)).fetchall()
        total_count = len(total)
        if total_count == 0:
            return {"user_id": user_id, "course_id": course_id, "completed": 0, "total": 0, "progress": 0.0}
        ids = [r[0] for r in total]
        completed = conn.execute(
            select(func.count()).select_from(lesson_completions).where(
                and_(lesson_completions.c.user_id == user_id, lesson_completions.c.lesson_id.in_(ids))
            )
        ).scalar()
        progress_percent = (completed / total_count) * 100.0
        return {"user_id": user_id, "course_id": course_id, "completed": int(completed), "total": total_count, "progress": round(progress_percent, 2)}


def post_rating(course_id: int, user_id: int, rating_value: float, review: str | None):
    with engine.begin() as conn:
        if not conn.execute(select(courses.c.id).where(courses.c.id == course_id)).fetchone():
            raise ValueError("Course not found")
        if not conn.execute(select(users.c.id).where(users.c.id == user_id)).fetchone():
            raise ValueError("User not found")
        
        enrolled = conn.execute(select(enrollments.c.id).where(and_(enrollments.c.user_id == user_id, enrollments.c.course_id == course_id))).fetchone()
        if not enrolled:
            raise PermissionError("User not enrolled, cannot rate")
        
        res = conn.execute(insert(ratings).values(user_id=user_id, course_id=course_id, rating=rating_value, review=review, rated_at=datetime.utcnow()))
        new_id = res.inserted_primary_key[0]
        return {"id": new_id, "user_id": user_id, "course_id": course_id, "rating": rating_value, "review": review}

def get_course_ratings(course_id: int):
    with engine.begin() as conn:
        rows = conn.execute(select(ratings.c.id, ratings.c.user_id, ratings.c.rating, ratings.c.review, ratings.c.rated_at).where(ratings.c.course_id == course_id).order_by(ratings.c.rated_at.desc())).fetchall()
        if not rows:
            return {"course_id": course_id, "count": 0, "average": 0.0, "ratings": []}
        ratings_list = [{"id": r[0], "user_id": r[1], "rating": r[2], "review": r[3], "rated_at": str(r[4])} for r in rows]
        avg = conn.execute(select(func.avg(ratings.c.rating)).where(ratings.c.course_id == course_id)).scalar() or 0.0
        return {"course_id": course_id, "count": len(rows), "average": round(float(avg), 2), "ratings": ratings_list}