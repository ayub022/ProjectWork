# from __future__ import annotations
# from datetime import datetime
# from typing import List, Optional
# from fastapi import FastAPI, HTTPException, Depends
# from pydantic import BaseModel, Field
# from sqlalchemy import (
#     Column, Integer, String, Text, DateTime, ForeignKey, create_engine
# )
# from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.orm import Session, sessionmaker
#
#
# omment_router
#
# DATABASE_URL = "sqlite:///./comments.db"
# engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Base = declarative_base()
#
#
# class CommentORM(Base):
#     __tablename__ = "comments"
#     id = Column(Integer, primary_key=True, index=True)
#     post_id = Column(Integer, nullable=False, index=True)
#     author_id = Column(Integer, nullable=False, index=True)
#     body = Column(Text, nullable=False)
#     created_at = Column(DateTime, default=datetime.utcnow)
#     parent_id = Column(Integer, ForeignKey("comments.id"), nullable=True)
#
#
# Base.metadata.create_all(bind=engine)
#
#
# class CommentCreate(BaseModel):
#     post_id: int
#     body: str = Field(..., min_length=1, max_length=5000)
#     parent_id: Optional[int] = None
#
#
# class CommentOut(CommentCreate):
#     id: int
#     author_id: int
#     created_at: datetime
#
#     class Config:
#         orm_mode = True
#
#
# class CommentService:
#     def __init__(self, db: Session):
#         self.db = db
#
#     def create(self, author_id: int, payload: CommentCreate) -> CommentORM:
#         if payload.parent_id:
#             parent = self.db.query(CommentORM).get(payload.parent_id)
#             if not parent or parent.post_id != payload.post_id:
#                 raise ValueError("Parent comment not found or wrong post")
#         comment = CommentORM(
#             post_id=payload.post_id,
#             author_id=author_id
#