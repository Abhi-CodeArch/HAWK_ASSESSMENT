# app/main.py
from fastapi import FastAPI, HTTPException
from .db import create_db
from .schemas import LessonCreate, CompleteRequest
from .crud import get_course_lessons, add_lesson_to_course, complete_lesson, get_progress

app = FastAPI(title="Assignment 3 - Lessons (minimal)")

# make sure DB tables exist
create_db()

@app.get("/")
def root():
    return {"msg": "Assignment 3 - lessons API"}

@app.get("/courses/{course_id}/lessons")
def lessons_get(course_id: int):
    try:
        return get_course_lessons(course_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/courses/{course_id}/lessons")
def lessons_post(course_id: int, payload: LessonCreate):
    try:
        return add_lesson_to_course(course_id, payload.title, payload.position)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/lessons/{lesson_id}/complete")
def lesson_complete(lesson_id: int, payload: CompleteRequest):
    try:
        return complete_lesson(lesson_id, payload.user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except PermissionError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/users/{user_id}/courses/{course_id}/progress")
def user_progress(user_id: int, course_id: int):
    try:
        return get_progress(user_id, course_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))