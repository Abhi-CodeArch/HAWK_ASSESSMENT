# app/schemas.py
from pydantic import BaseModel, Field
from typing import Optional

class EnrollRequest(BaseModel):
    user_id: int = Field(..., example=1)

class LessonCreate(BaseModel):
    title: str = Field(..., example="Intro")
    position: int = Field(..., example=1)

class CompleteRequest(BaseModel):
    user_id: int = Field(..., example=1)

class RatingCreate(BaseModel):
    user_id: int = Field(..., example=1)
    rating: float = Field(..., example=4.5)
    review: Optional[str] = Field(None, example="Good course")