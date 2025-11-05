from sys import exception
from database.photo_service import create_photo_db
from fastapi import APIRouter, UploadFile, File
import random


photo_router = APIRouter(prefix="/photo", tags=["PhotoAPI"])



@photo_router.post("/add_photo")
async def main(pid: int, photo_file:UploadFile = File(...)):
    file_id = random.randint(1, 1_000_000)
    if photo_file:
        try:
            with open(f"database/images/photo_{file_id}_{pid}.jpg", "wb") as photo:
                photo_to_save = await photo_file.read()
                photo.write(photo_to_save)
                result = create_photo_db(pid, photo.name)
                if result:
                    return {"status": 1, "message": "Фото успешно добавлено"}
                return {"status": 0, "message": "Проблема с бд"}
        except Exception as e:
            return {"status": 0, "message": e}

