#!/usr/bin/env python3
"""
db.py — Database Manager
Handles all database operations
"""

from datetime import datetime
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from .models import Base, Conversation, Memory, Reminder, Setting, ControlLog, init_db
from persona_ai.utils.logger import logger
from persona_ai.utils.errors import DatabaseError

class DatabaseManager:
    """Manages all database operations"""
    
    def __init__(self, db_path="data/databases/persona_ai.db"):
        """Initialize database manager"""
        self.db_path = db_path
        
        try:
            # Initialize database
            self.engine = init_db(db_path)
            Session = sessionmaker(bind=self.engine)
            self.session = Session()
            
            logger.info(f"Database initialized: {db_path}")
        except Exception as e:
            logger.error(f"Database initialization error: {e}")
            raise DatabaseError(f"Failed to initialize database: {e}")
    
    # ========== CONVERSATIONS ==========
    
    def add_conversation(self, user_message, ai_response, user_name="User", ai_name="Persona"):
        """Add conversation to database"""
        try:
            conv = Conversation(
                user_message=user_message,
                ai_response=ai_response,
                user_name=user_name,
                ai_name=ai_name,
                timestamp=datetime.now()
            )
            self.session.add(conv)
            self.session.commit()
            logger.info(f"Conversation saved: {user_message[:50]}")
            return conv
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error saving conversation: {e}")
            raise DatabaseError(f"Failed to save conversation: {e}")
    
    def get_conversations(self, limit=100):
        """Get recent conversations"""
        try:
            conversations = self.session.query(Conversation).order_by(Conversation.timestamp.desc()).limit(limit).all()
            return conversations
        except Exception as e:
            logger.error(f"Error retrieving conversations: {e}")
            raise DatabaseError(f"Failed to retrieve conversations: {e}")
    
    def search_conversations(self, keyword):
        """Search conversations by keyword"""
        try:
            results = self.session.query(Conversation).filter(
                (Conversation.user_message.like(f"%{keyword}%")) |
                (Conversation.ai_response.like(f"%{keyword}%"))
            ).all()
            return results
        except Exception as e:
            logger.error(f"Error searching conversations: {e}")
            raise DatabaseError(f"Failed to search conversations: {e}")
    
    # ========== MEMORIES ==========
    
    def add_memory(self, text, category="general"):
        """Add memory to database"""
        try:
            memory = Memory(
                text=text,
                category=category,
                timestamp=datetime.now(),
                is_active=True
            )
            self.session.add(memory)
            self.session.commit()
            logger.info(f"Memory added: {text[:50]}")
            return memory
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error saving memory: {e}")
            raise DatabaseError(f"Failed to save memory: {e}")
    
    def get_all_memories(self):
        """Get all active memories"""
        try:
            memories = self.session.query(Memory).filter(Memory.is_active == True).all()
            return memories
        except Exception as e:
            logger.error(f"Error retrieving memories: {e}")
            raise DatabaseError(f"Failed to retrieve memories: {e}")
    
    def get_memories_text(self):
        """Get all memories as formatted text for AI context"""
        try:
            memories = self.get_all_memories()
            if not memories:
                return "No memories stored yet."
            
            text = "Here are things to remember about the user:\n"
            for mem in memories:
                text += f"- {mem.text}\n"
            return text
        except Exception as e:
            logger.error(f"Error formatting memories: {e}")
            return "No memories available."
    
    def delete_memory(self, memory_id):
        """Soft delete memory (mark as inactive)"""
        try:
            memory = self.session.query(Memory).filter(Memory.id == memory_id).first()
            if memory:
                memory.is_active = False
                self.session.commit()
                logger.info(f"Memory deleted: {memory_id}")
            return memory
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error deleting memory: {e}")
            raise DatabaseError(f"Failed to delete memory: {e}")
    
    # ========== REMINDERS ==========
    
    def add_reminder(self, text, scheduled_time):
        """Add reminder"""
        try:
            reminder = Reminder(
                text=text,
                scheduled_time=scheduled_time,
                created_at=datetime.now(),
                is_completed=False
            )
            self.session.add(reminder)
            self.session.commit()
            logger.info(f"Reminder added: {text}")
            return reminder
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error saving reminder: {e}")
            raise DatabaseError(f"Failed to save reminder: {e}")
    
    def get_pending_reminders(self):
        """Get reminders that are due"""
        try:
            now = datetime.now()
            reminders = self.session.query(Reminder).filter(
                (Reminder.is_completed == False) &
                (Reminder.scheduled_time <= now)
            ).all()
            return reminders
        except Exception as e:
            logger.error(f"Error retrieving reminders: {e}")
            raise DatabaseError(f"Failed to retrieve reminders: {e}")
    
    def mark_reminder_complete(self, reminder_id):
        """Mark reminder as completed"""
        try:
            reminder = self.session.query(Reminder).filter(Reminder.id == reminder_id).first()
            if reminder:
                reminder.is_completed = True
                reminder.notification_sent = True
                self.session.commit()
                logger.info(f"Reminder completed: {reminder_id}")
            return reminder
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error updating reminder: {e}")
            raise DatabaseError(f"Failed to update reminder: {e}")
    
    # ========== SETTINGS ==========
    
    def set_setting(self, key, value):
        """Save or update setting"""
        try:
            setting = self.session.query(Setting).filter(Setting.key == key).first()
            if setting:
                setting.value = value
                setting.updated_at = datetime.now()
            else:
                setting = Setting(key=key, value=value)
                self.session.add(setting)
            self.session.commit()
            logger.info(f"Setting saved: {key}")
            return setting
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error saving setting: {e}")
            raise DatabaseError(f"Failed to save setting: {e}")
    
    def get_setting(self, key, default=None):
        """Get setting value"""
        try:
            setting = self.session.query(Setting).filter(Setting.key == key).first()
            return setting.value if setting else default
        except Exception as e:
            logger.error(f"Error retrieving setting: {e}")
            return default
    
    # ========== CONTROL LOGS ==========
    
    def log_action(self, action_type, description, status="success", error_message=None):
        """Log computer/IoT control action"""
        try:
            log = ControlLog(
                action_type=action_type,
                action_description=description,
                status=status,
                error_message=error_message,
                timestamp=datetime.now()
            )
            self.session.add(log)
            self.session.commit()
            logger.info(f"Action logged: {action_type} - {description[:50]}")
            return log
        except Exception as e:
            self.session.rollback()
            logger.error(f"Error logging action: {e}")
    
    def get_action_logs(self, action_type=None, limit=100):
        """Get control action logs"""
        try:
            query = self.session.query(ControlLog)
            if action_type:
                query = query.filter(ControlLog.action_type == action_type)
            logs = query.order_by(ControlLog.timestamp.desc()).limit(limit).all()
            return logs
        except Exception as e:
            logger.error(f"Error retrieving logs: {e}")
            return []
    
    # ========== UTILITY ==========
    
    def close(self):
        """Close database connection"""
        try:
            self.session.close()
            logger.info("Database connection closed")
        except Exception as e:
            logger.error(f"Error closing database: {e}")
    
    def backup(self, backup_path="data/backups/persona_ai_backup.db"):
        """Backup database"""
        try:
            import shutil
            import os
            os.makedirs(os.path.dirname(backup_path), exist_ok=True)
            shutil.copy(self.db_path, backup_path)
            logger.info(f"Database backed up to: {backup_path}")
            return backup_path
        except Exception as e:
            logger.error(f"Backup error: {e}")
            raise DatabaseError(f"Failed to backup database: {e}")
