
import os
import sqlalchemy
from sqlalchemy import (
    MetaData, Table, Column, Integer, Float, String,
    ForeignKey, DateTime, UniqueConstraint
)
from datetime import datetime

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DB_FILE = os.path.join(BASE_DIR, "test.db")
DATABASE_URL = f"sqlite:///{DB_FILE}"


engine = sqlalchemy.create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
metadata = MetaData()


users = Table("users", metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String, nullable=False)
)


courses = Table("courses", metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String, nullable=False)
)


lessons = Table("lessons", metadata,
    Column("id", Integer, primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id")),
    Column("title", String)
)


enrollments = Table("enrollments", metadata,
    Column("id", Integer, primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("course_id", Integer, ForeignKey("courses.id")),
    UniqueConstraint("user_id", "course_id", name="uix_user_course")
)


ratings = Table("ratings", metadata,
    Column("id", Integer, primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id"), nullable=False),
    Column("course_id", Integer, ForeignKey("courses.id"), nullable=False),
    Column("rating", Float, nullable=False),
    Column("review", String, nullable=True),
    Column("rated_at", DateTime, default=datetime.utcnow),
    UniqueConstraint("user_id", "course_id", name="uix_user_course_rating")
)

def create_tables():
    os.makedirs(BASE_DIR, exist_ok=True)
    metadata.create_all(engine)