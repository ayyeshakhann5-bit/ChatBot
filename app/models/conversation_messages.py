from app.database.database import Base
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
from app.models.conversation import Conversation

class ConversationMessages(Base):
  __tablename__="conversation_messages"
  message_id = Column(Integer, primary_key=True, autoincrement=True)
  conversation_id=Column(String(36),ForeignKey("conversations.conversation_id"),nullable=False)
  sender = Column(String(20), nullable=False)
  message_text = Column(Text, nullable=False)
  created_at=Column(DateTime,default=datetime.utcnow)
  
  conversation=relationship("Conversation", back_populates="messages")