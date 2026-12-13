from app.database.database import SessionLocal
from app.models.conversation import Conversation
from app.services.exceptions import ConversationNotFound

def get_conversation_details(conversation_id: str):
  db=SessionLocal()
  try:
      conversation=db.query(Conversation).filter(
    Conversation.conversation_id==conversation_id
  ).first()
  
      if conversation is None:
       raise ConversationNotFound("Conversation record not found")
     
      return{
       "conversation_id":conversation.conversation_id,
       "employee_id":conversation.employee_id,
       "created_at":conversation.created_at,
       "is_active":conversation.is_active
     }
  

  finally:
    db.close()
  
