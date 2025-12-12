
from pydantic import BaseModel, Field

class LessonCreate(BaseModel):
    title: str = Field(..., example="Intro")
    position: int = Field(..., example=1)

class CompleteRequest(BaseModel):
    user_id: int = Field(..., example=1)