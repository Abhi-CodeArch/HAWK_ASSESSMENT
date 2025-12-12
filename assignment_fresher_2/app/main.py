
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
from sqlalchemy import select, func
from app.db import (
    engine, users, courses, lessons, enrollments, ratings, create_tables, DB_FILE
)

create_tables()
app = FastAPI(title="Course Rating API")
print("Using DB:", DB_FILE)


class RatingIn(BaseModel):
    user_id: int
    rating: float
    review: str | None = None

class RatingOut(BaseModel):
    user_id: int
    course_id: int
    rating: float
    review: str | None = None
    rated_at: str


@app.post("/courses/{course_id}/rating", response_model=RatingOut)
def post_rating(course_id: int, payload: RatingIn):
    with engine.begin() as conn:
       
        user_row = conn.execute(select(users).where(users.c.id == payload.user_id)).fetchone()
        if not user_row:
            raise HTTPException(status_code=404, detail="user_not_found")

      
        course_row = conn.execute(select(courses).where(courses.c.id == course_id)).fetchone()
        if not course_row:
            raise HTTPException(status_code=404, detail="course_not_found")

       
        enr = conn.execute(
            select(enrollments).where(
                (enrollments.c.user_id == payload.user_id) & (enrollments.c.course_id == course_id)
            )
        ).fetchone()
        if not enr:
            raise HTTPException(status_code=403, detail="user_not_enrolled")

       
        existing = conn.execute(
            select(ratings).where(
                (ratings.c.user_id == payload.user_id) & (ratings.c.course_id == course_id)
            )
        ).fetchone()

        rated_at = datetime.utcnow().isoformat()
        if existing:
            conn.execute(
                ratings.update()
                .where(ratings.c.id == existing.id)
                .values(rating=payload.rating, review=payload.review, rated_at=datetime.utcnow())
            )
        else:
            conn.execute(
                ratings.insert().values(
                    user_id=payload.user_id,
                    course_id=course_id,
                    rating=payload.rating,
                    review=payload.review,
                    rated_at=datetime.utcnow()
                )
            )

    return RatingOut(
        user_id=payload.user_id,
        course_id=course_id,
        rating=payload.rating,
        review=payload.review,
        rated_at=rated_at
    )

@app.get("/courses/{course_id}/rating")
def get_course_rating(course_id: int):
    with engine.connect() as conn:
        course_row = conn.execute(select(courses).where(courses.c.id == course_id)).fetchone()
        if not course_row:
            raise HTTPException(status_code=404, detail="course_not_found")

        agg = conn.execute(
            select(
                func.count(ratings.c.id).label("count"),
                func.avg(ratings.c.rating).label("avg_rating")
            ).where(ratings.c.course_id == course_id)
        ).fetchone()

        rows = conn.execute(select(ratings).where(ratings.c.course_id == course_id)).fetchall()
        ratings_list = [
            {"user_id": r.user_id, "rating": r.rating, "review": r.review, "rated_at": r.rated_at.isoformat() if r.rated_at else None}
            for r in rows
        ]

    return {
        "course_id": course_id,
        "rating_count": int(agg.count or 0),
        "average_rating": float(agg.avg_rating) if agg.avg_rating is not None else None,
        "ratings": ratings_list
    }