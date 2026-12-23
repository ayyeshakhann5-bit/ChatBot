from app.database.database import SessionLocal
from app.models.conversation_messages import ConversationMessages
from app.models.conversation import Conversation
from fastapi import Depends
from app.core.auth import get_current_employee

def get_conversation_messages(conversation_id: str,employee_id:int=Depends(get_current_employee)):
    db=SessionLocal()
    try:
      conversation_messages=db.query(ConversationMessages).join(Conversation).filter(
          Conversation.conversation_id==conversation_id,
          Conversation.employee_id==employee_id
        ).order_by(
          ConversationMessages.created_at,
          ConversationMessages.message_id
        ).all()

      return [
          {
              "message_id":message.message_id,
              "conversation_id":message.conversation_id,
              "sender":message.sender,
              "message_text":message.message_text,
              "created_at":message.created_at
          }
          for message in conversation_messages
      ]
    finally:
      db.close()
      

          

      
