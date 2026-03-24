from sqlalchemy import Column, Integer, Date, String, ForeignKey, TIMESTAMP
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base

class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey("books.id", ondelete="RESTRICT"))
    member_id = Column(Integer, ForeignKey("members.id", ondelete="RESTRICT"))
    due_date = Column(Date, nullable=False)
    returned_date = Column(Date, nullable=True)
    status = Column(String(20), nullable=False)
    fine_per_day = Column(Integer, default=5)
    created_at = Column(TIMESTAMP, server_default=func.now())

    book = relationship("Book", back_populates="loans")
    member = relationship("Member", back_populates="loans")