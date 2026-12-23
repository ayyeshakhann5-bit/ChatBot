from app.database.database import SessionLocal
from app.models.conversation import Conversation
from app.services.exceptions import ConversationNotFound
from app.core.auth import get_current_employee
from fastapi import Depends

def get_conversation_details(conversation_id: str,employee_id:int=Depends(get_current_employee)):
  db=SessionLocal()
  try:
      conversation=db.query(Conversation).filter(
    Conversation.conversation_id==conversation_id,
    Conversation.employee_id==employee_id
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
  
