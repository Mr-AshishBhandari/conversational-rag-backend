from datetime import date, time, datetime
from pydantic import BaseModel, EmailStr


class BookingCreate(BaseModel):

    name: str
    email: EmailStr
    interview_date: date
    interview_time: time


class BookingResponse(BaseModel):

    id: int
    name: str
    email: EmailStr
    interview_date: date
    interview_time: time
    created_at: datetime

    class Config:
        from_attributes = True