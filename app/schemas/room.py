from datetime import time
from pydantic import BaseModel, ConfigDict


class SlotOut(BaseModel):
    id: int
    start_time: time
    end_time: time

    model_config = ConfigDict(from_attributes=True)


class RoomOut(BaseModel):
    id: int
    name: str
    slots: list[SlotOut]

    model_config = ConfigDict(from_attributes=True)



class SlotAvailabilityOut(SlotOut):
    is_booked: bool
    booked_by_user_id: int | None = None


class RoomAvailabilityOut(BaseModel):
    id: int
    name: str
    slots: list[SlotAvailabilityOut]