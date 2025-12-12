
from fastapi import FastAPI, HTTPException
from .db import create_db
from .schemas import EnrollRequest, LessonCreate, CompleteRequest, RatingCreate
from .crud import (
    enroll_user, get_course_lessons, add_lesson_to_course,
    complete_lesson, get_progress, post_rating, get_course_ratings
)

app = FastAPI(title="Combined Assignments (Enroll/Lessons/Progress/Ratings)")

create_db()

@app.get("/")
def root():
    return {"msg": "Combined assignments API (enroll/lessons/progress/ratings)"}


@app.post("/courses/{course_id}/enroll")
def api_enroll(course_id: int, payload: EnrollRequest):
    try:
        return enroll_user(course_id, payload.user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/courses/{course_id}/lessons")
def api_get_lessons(course_id: int):
    try:
        return get_course_lessons(course_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/courses/{course_id}/lessons")
def api_add_lesson(course_id: int, payload: LessonCreate):
    try:
        return add_lesson_to_course(course_id, payload.title, payload.position)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/lessons/{lesson_id}/complete")
def api_complete_lesson(lesson_id: int, payload: CompleteRequest):
    try:
        return complete_lesson(lesson_id, payload.user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except PermissionError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/users/{user_id}/courses/{course_id}/progress")
def api_progress(user_id: int, course_id: int):
    try:
        return get_progress(user_id, course_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/courses/{course_id}/rating")
def api_post_rating(course_id: int, payload: RatingCreate):
    try:
        return post_rating(course_id, payload.user_id, payload.rating, payload.review)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except PermissionError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/courses/{course_id}/rating")
def api_get_rating(course_id: int):
    try:
        return get_course_ratings(course_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))