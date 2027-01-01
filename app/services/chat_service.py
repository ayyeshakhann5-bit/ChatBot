import logging
from app.services.exceptions import EmployeeNotFoundError,ConversationNotFound
from app.database.database import SessionLocal
from app.models.employee import Employee
from app.models.conversation import Conversation
from app.services.conversation_context_service import get_conversation_context
from app.models.conversation_messages import ConversationMessages
from app.services.llm_service import generate_response
from app.services.employee_service import get_employee_profile
from app.services.payroll_service import get_payroll_details,get_payroll
from app.services.hr_case_service import get_hr_case_details,get_employee_hr_cases
from app.services.retrieval_service import search_similar_chunks
from app.services.workday_service import get_workday_payroll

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
      
      for row in conversation_context:
        print(row.sender,":",row.message_text)
      
      new_message=ConversationMessages(
        conversation_id=conversation_id,
        sender="employee",
        message_text=message
      )
      employee_data=get_employee_profile(db,employee_id)
      payroll_data=get_workday_payroll(employee_id)
      print("payroll data type:",type(payroll_data).__name__)
      print("payroll returned:",payroll_data)
      hr_data=get_employee_hr_cases(employee_id)
      retrieved_chunks=search_similar_chunks(message)
      policy_context="\n\n".join(
                                 chunk["chunk_text"] for chunk in retrieved_chunks
                                 )
      print("RETRIEVED POLICY CONTEXT:")
      print(policy_context)
      
      
      assistant_response=generate_response(message,conversation_context,employee_data,payroll_data,hr_data,policy_context)
      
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