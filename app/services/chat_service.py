import logging
from app.services.exceptions import EmployeeNotFoundError,ConversationNotFound
from app.database.database import SessionLocal
from app.models.employee import Employee
from app.models.conversation import Conversation
from app.services.conversation_context_service import get_conversation_context
from app.models.conversation_messages import ConversationMessages

logging.basicConfig(level=logging.INFO)
logger=logging.getLogger(__name__)

def process_chat(employee_id:int,message:str,conversation_id: str):
    logger.info("Processing chat request")
    db=SessionLocal()
    try:
      employee=db.query(Employee).filter(
        Employee.employee_id==employee_id
      ).first()
      
      if employee is None:
       logger.warning("Chat request failed: employee not found")
       raise EmployeeNotFoundError("Employee Not found")
     
      conversation=db.query(Conversation).filter(
        Conversation.conversation_id==conversation_id,
        Conversation.employee_id==employee_id,
        Conversation.is_active==True
      ).first()
      
      if conversation is None:
       raise ConversationNotFound("Conversation not found or inactive")
     
      conversation_context=get_conversation_context(conversation_id)
      
      new_message=ConversationMessages(
        conversation_id=conversation_id,
        sender="employee",
        message_text=message
      )
      
      
      
      
      
      assistant_response=f"Hello {employee.name}! How can I help you with your HR queries?"
      
      conversationMessages=ConversationMessages(
        conversation_id=conversation_id,  
        sender="assistant",
        message_text=assistant_response
      )
      
      db.add(new_message)
      db.add(conversationMessages)
      db.commit()
      db.refresh(new_message)
      db.refresh(conversationMessages)
                    
      return{
       "employee_id":employee_id,
       "user_message":message,
       "response":assistant_response
      }
      
    except Exception as e:
      db.rollback()  
      logger.exception(f"Error processing chat request: {e}")
      raise
  
    finally:
     db.close()  