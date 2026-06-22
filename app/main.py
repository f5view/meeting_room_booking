from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.config import settings
from app.db.session import engine, Base, SessionLocal
from app.db.init_db import init_db

from app.api.auth import router as auth_router
from app.api.rooms import router as rooms_router
from app.api.bookings import router as bookings_router
import app.models


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        init_db(db)
    finally:
        db.close()
        
    yield


app = FastAPI(
    title="Сервис бронирования переговорных",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(auth_router, prefix="/api/v1")
app.include_router(rooms_router, prefix="/api/v1")
app.include_router(bookings_router, prefix="/api/v1")


@app.get("/ping")
def ping():
    return {"status": "ok", "secret_key_configured": bool(settings.SECRET_KEY)}