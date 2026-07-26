from sqlalchemy import Column, Integer, String, Date, Time, DateTime
from sqlalchemy.sql import func

from .database import Base


class InterviewBooking(Base):

    __tablename__ = "interview_bookings"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(150), nullable=False, index=True)

    interview_date = Column(Date, nullable=False)

    interview_time = Column(Time, nullable=False)

    created_at = Column(DateTime, server_default=func.now())
