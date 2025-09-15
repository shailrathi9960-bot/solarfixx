from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, DateTime, Text
from sqlalchemy.sql import func

from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    automation_enabled = Column(Boolean, default=False, nullable=False)


class AiRecommendation(Base):
    __tablename__ = "ai_recommendations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    recommendation_text = Column(String, nullable=False)
    command = Column(String, nullable=False)
    delivered = Column(Boolean, default=False, nullable=False)


class DeviceCommandLog(Base):
    __tablename__ = "device_command_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    command_sent = Column(String, nullable=False)
    source = Column(String, default="AI_AUTOMATION", nullable=False)
    status = Column(String, nullable=False)  # e.g., 'SUCCESS', 'FAILED'
    response_details = Column(Text, nullable=True)
