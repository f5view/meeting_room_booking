from datetime import date
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.api.dependencies import get_current_user
from app.models.room import Room
from app.models.booking import Booking
from app.schemas.room import RoomAvailabilityOut, SlotAvailabilityOut
from app.models.user import User

router = APIRouter(prefix="/rooms", tags=["Комнаты"])


@router.get("/availability", response_model=list[RoomAvailabilityOut])
def get_rooms_availability(
    booking_date: date = Query(..., description="Дата для проверки занятости (YYYY-MM-DD)"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user) 
):
    rooms = db.query(Room).all()
    result = []

    for room in rooms:
        bookings = db.query(Booking).filter(
            Booking.room_id == room.id,
            Booking.booking_date == booking_date
        ).all()
        
        booked_slots = {b.slot_id: b.user_id for b in bookings}

        slots_availability = []
        for slot in room.slots:
            is_booked = slot.id in booked_slots
            slots_availability.append(
                SlotAvailabilityOut(
                    id=slot.id,
                    start_time=slot.start_time,
                    end_time=slot.end_time,
                    is_booked=is_booked,
                    booked_by_user_id=booked_slots.get(slot.id) if is_booked else None
                )
            )
        
        result.append(
            RoomAvailabilityOut(
                id=room.id,
                name=room.name,
                slots=slots_availability
            )
        )

    return result