from database import get_db
from database.models import PostPhoto
from database.postservice import post_with_id


def create_photo_db( pid, photo_path):
    db = next(get_db())
    if post_with_id:
        new_photo = PostPhoto(photo_path=photo_path, pid=pid)
        db.add(new_photo)
        db.commit()
        return True
    return False
