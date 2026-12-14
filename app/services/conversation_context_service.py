from app.database.database import SessionLocal
from app.models.conversation_messages import ConversationMessages
from sqlalchemy import desc


def get_conversation_context(conversation_id:str):
  db=SessionLocal()
  try:
    conversation_message=db.query(ConversationMessages).filter(
    ConversationMessages.conversation_id==conversation_id
    ).order_by(desc(ConversationMessages.created_at),desc(ConversationMessages.message_id)).limit(10).all()
        
    conversation_message.reverse()
    
    return conversation_message
  finally:
     db.close()
   
  
  
  
  