import logging
from app.services.exceptions import EmployeeNotFoundError
from app.database.database import SessionLocal
from app.models.employee import Employee

logging.basicConfig(level=logging.INFO)
logger=logging.getLogger(__name__)

def process_chat(employee_id:int,message:str):
    logger.info("Processing chat request")
    db=SessionLocal()
    try:
      
      
      employee=db.query(Employee).filter(
        Employee.employee_id==employee_id
      ).first()
    
      if employee is None:
       logger.warning("Chat request failed: employee not found")
       raise EmployeeNotFoundError("Employee Not found")
            
      return{
       "employee_id":employee_id,
       "user_message":message,
       "response":f"Hello {employee.name}! How can I help you with your HR queries?"
      }
  
    finally:
     db.close()  