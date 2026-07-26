from sqlalchemy.orm import Session

from . import models, schemas


def create_booking(
    db: Session,
    booking: schemas.BookingCreate
):

    db_booking = models.InterviewBooking(
        name=booking.name,
        email=booking.email,
        interview_date=booking.interview_date,
        interview_time=booking.interview_time
    )

    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)

    return db_booking



def get_bookings(db: Session):

    return (
        db.query(models.InterviewBooking)
        .all()
    )



def get_booking(
    db: Session,
    booking_id: int
):

    return (
        db.query(models.InterviewBooking)
        .filter(
            models.InterviewBooking.id == booking_id
        )
        .first()
    )



def delete_booking(
    db: Session,
    booking_id: int
):

    booking = get_booking(db, booking_id)

    if booking:
        db.delete(booking)
        db.commit()

    return booking