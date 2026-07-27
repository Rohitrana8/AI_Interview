from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    DateTime
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


# =====================================================
# User Model
# =====================================================

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False)

    password = Column(String(255), nullable=False)

    resume = Column(String(255), nullable=True)

    interviews = relationship(
        "Interview",
        back_populates="user",
        cascade="all, delete-orphan"
    )


# =====================================================
# Interview Model
# =====================================================

class Interview(Base):
    __tablename__ = "interviews"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    status = Column(
        String(50),
        default="In Progress"
    )

    overall_score = Column(Integer, default=0)

    hr_score = Column(Integer, default=0)

    technical_score = Column(Integer, default=0)

    coding_score = Column(Integer, default=0)

    total_questions = Column(Integer, default=10)

    answered_questions = Column(Integer, default=0)

    user = relationship(
        "User",
        back_populates="interviews"
    )

    answers = relationship(
        "InterviewAnswer",
        back_populates="interview",
        cascade="all, delete-orphan"
    )


# =====================================================
# Interview Answer Model
# =====================================================

class InterviewAnswer(Base):
    __tablename__ = "interview_answers"

    id = Column(Integer, primary_key=True, index=True)

    interview_id = Column(
        Integer,
        ForeignKey("interviews.id"),
        nullable=False
    )

    question = Column(Text, nullable=False)

    answer = Column(Text, nullable=False)

    feedback = Column(Text)

    score = Column(Integer, default=0)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    interview = relationship(
        "Interview",
        back_populates="answers"
    )