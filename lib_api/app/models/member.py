from sqlalchemy import Column, Integer, String, TIMESTAMP
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base

class Member(Base):
    __tablename__ = "members"

    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)
    email = Column(String(200), unique=True, nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())

    loans = relationship("Loan", back_populates="member")