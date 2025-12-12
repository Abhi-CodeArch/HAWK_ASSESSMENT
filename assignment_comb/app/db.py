
import os
from sqlalchemy import (
    create_engine, MetaData, Table, Column, Integer, String, ForeignKey,
    DateTime, Float, UniqueConstraint, Text
)
from datetime import datetime

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DB_FILE = os.path.join(BASE_DIR, "test.db")
DATABASE_URL = f"sqlite:///{DB_FILE}"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
metadata = MetaData()


users = Table(
    "users", metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String, nullable=False)
)


courses = Table(
    "courses", metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String, nullable=False),
    Column("description", Text, nullable=True)
)


lessons = Table(
    "lessons", metadata,
    Column("id", Integer, primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id")),
    Column("title", String, nullable=False),
    Column("position", Integer, nullable=False)
)


enrollments = Table(
    "enrollments", metadata,
    Column("id", Integer, primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("course_id", Integer, ForeignKey("courses.id")),
    UniqueConstraint("user_id", "course_id", name="uix_user_course")
)

lesson_completions = Table(
    "lesson_completions", metadata,
    Column("id", Integer, primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("lesson_id", Integer, ForeignKey("lessons.id")),
    Column("completed_at", DateTime, default=datetime.utcnow),
    UniqueConstraint("user_id", "lesson_id", name="uix_user_lesson")
)

ratings = Table(
    "ratings", metadata,
    Column("id", Integer, primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("course_id", Integer, ForeignKey("courses.id")),
    Column("rating", Float, nullable=False),  
    Column("review", Text, nullable=True),
    Column("rated_at", DateTime, default=datetime.utcnow)
)

def create_db():
    """Create all tables if missing."""
    metadata.create_all(engine)