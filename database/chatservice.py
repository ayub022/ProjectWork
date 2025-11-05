from database import get_db
from database.models import Message

def create_message_db(text: str, sender_id: int, dialog_id: int) -> bool:
    with next(get_db()) as db:
        new_msg = Message(text=text, sender_id=sender_id, dialog_id=dialog_id)
        db.add(new_msg)
        db.commit()
        return True


def get_messages_db(dialog_id: int, limit: int = 100, offset: int = 0):
    with next(get_db()) as db:
        return (
            db.query(Message)
            .filter_by(dialog_id=dialog_id)
            .order_by(Message.created_at.desc())
            .limit(limit)
            .offset(offset)
            .all()
        )


def get_message_by_id_db(message_id: int):
    with next(get_db()) as db:
        return db.query(Message).filter_by(id=message_id).first()


def delete_message_db(message_id: int) -> bool:
    with next(get_db()) as db:
        msg = db.query(Message).filter_by(id=message_id).first()
        if msg:
            db.delete(msg)
            db.commit()
            return True
        return False


def update_message_db(message_id: int, new_text: str) -> bool:
    with next(get_db()) as db:
        msg = db.query(Message).filter_by(id=message_id).first()
        if msg:
            msg.text = new_text
            db.commit()
            return True
        return False