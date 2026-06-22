from datetime import time
from sqlalchemy.orm import Session
from app.models.room import Room, Slot


def init_db(db: Session) -> None:
    if db.query(Room).first() is not None:
        return

    room_data = [
        {
            "name": "Сириус (Малая переговорная)",
            "slots": [
                ("09:00", "11:00"),
                ("11:00", "13:00"),
                ("13:00", "15:00"),
                ("15:00", "17:00"),
                ("17:00", "19:00")
            ]
        },
        {
            "name": "Орион (Большая конференц-комната)",
            "slots": [
                ("10:00", "12:00"),
                ("12:00", "14:00"),
                ("14:00", "16:00"),
                ("16:00", "18:00")
            ]
        }
    ]

    for item in room_data:
        room = Room(name=item["name"])
        db.add(room)
        db.flush()  
        
        for start_str, end_str in item["slots"]:
            start_h, start_m = map(int, start_str.split(":"))
            end_h, end_m = map(int, end_str.split(":"))
            
            slot = Slot(
                room_id=room.id,
                start_time=time(hour=start_h, minute=start_m),
                end_time=time(hour=end_h, minute=end_m)
            )
            db.add(slot)
            
    db.commit()