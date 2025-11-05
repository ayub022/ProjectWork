from pydantic import BaseModel


class CommentSchema(BaseModel):
    post_id: int
    author_id: int
    text: str


class CommentRead(CommentSchema):
    id: int
    created_at: str