from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastmcp import FastMCP

from .database import Base, engine, get_db
from . import schemas, crud

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Interview Booking API", version="1.0")


@app.get("/")
def health_check():

    return {"status": "running"}


@app.post("/bookings", response_model=schemas.BookingResponse)
def create_booking(booking: schemas.BookingCreate, db: Session = Depends(get_db)):

    return crud.create_booking(db, booking)


@app.get("/bookings", response_model=list[schemas.BookingResponse])
def list_bookings(db: Session = Depends(get_db)):

    return crud.get_bookings(db)


@app.get("/bookings/{booking_id}", response_model=schemas.BookingResponse)
def get_booking(booking_id: int, db: Session = Depends(get_db)):

    booking = crud.get_booking(db, booking_id)

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    return booking


@app.delete("/bookings/{booking_id}")
def remove_booking(booking_id: int, db: Session = Depends(get_db)):

    booking = crud.delete_booking(db, booking_id)

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    return {"message": "Booking deleted"}


mcp = FastMCP.from_fastapi(app=app)

if __name__=='__main__':
    mcp.run(transport='http',host="127.0.0.1", port=8000)