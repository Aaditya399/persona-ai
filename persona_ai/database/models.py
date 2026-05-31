#!/usr/bin/env python3
"""
models.py — Database Models
SQLAlchemy models for Persona AI
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class Conversation(Base):
    """Store conversation messages"""
    __tablename__ = "conversations"
    
    id = Column(Integer, primary_key=True)
    user_message = Column(Text, nullable=False)
    ai_response = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.now)
    user_name = Column(String(100), default="User")
    ai_name = Column(String(100), default="Persona")

class Memory(Base):
    """Store user memories"""
    __tablename__ = "memories"
    
    id = Column(Integer, primary_key=True)
    text = Column(Text, nullable=False)
    category = Column(String(50), default="general")
    timestamp = Column(DateTime, default=datetime.now)
    is_active = Column(Boolean, default=True)

class Reminder(Base):
    """Store reminders"""
    __tablename__ = "reminders"
    
    id = Column(Integer, primary_key=True)
    text = Column(Text, nullable=False)
    scheduled_time = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    is_completed = Column(Boolean, default=False)
    notification_sent = Column(Boolean, default=False)

class Setting(Base):
    """Store user settings"""
    __tablename__ = "settings"
    
    id = Column(Integer, primary_key=True)
    key = Column(String(100), unique=True, nullable=False)
    value = Column(Text, nullable=False)
    updated_at = Column(DateTime, default=datetime.now)

class ControlLog(Base):
    """Log computer/IoT control actions"""
    __tablename__ = "control_logs"
    
    id = Column(Integer, primary_key=True)
    action_type = Column(String(50), nullable=False)  # file, command, device, etc
    action_description = Column(Text, nullable=False)
    status = Column(String(20), default="success")  # success, failed, pending
    timestamp = Column(DateTime, default=datetime.now)
    error_message = Column(Text, nullable=True)

def init_db(database_path="data/databases/persona_ai.db"):
    """Initialize database"""
    engine = create_engine(f"sqlite:///{database_path}")
    Base.metadata.create_all(engine)
    return engine

def get_session(database_path="data/databases/persona_ai.db"):
    """Get database session"""
    engine = create_engine(f"sqlite:///{database_path}")
    Session = sessionmaker(bind=engine)
    return Session()
