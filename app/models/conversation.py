from app.database.database import Base
import uuid
from sqlalchemy.orm import relationship
from datetime import datetime

from sqlalchemy import Column, String, Integer, DateTime, Boolean, ForeignKey

class Conversation(Base):
  __tablename__="conversations"
  conversation_id=Column(String(36),primary_key=True,default=lambda:str(uuid.uuid4()))
  employee_id=Column(Integer,ForeignKey("employees.employee_id"),nullable=False)
  created_at=Column(DateTime,default=datetime.utcnow)
  is_active=Column(Boolean,default=True)
  
  messages=relationship("ConversationMessages", back_populates="conversation")
  
  