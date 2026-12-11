import logging

logging.basicConfig(level=logging.INFO)

logger=logging.getLogger(__name__)
from app.services.exceptions import EmployeeNotFoundError
employees={
  101:"Ayesha",
  102:"Rahul",
  103:"Harsh"
}

def process_chat(employee_id:int,message:str):
  logger.info("Processing chat request")
  if employee_id not in employees:
    logger.warning("Chat request failed: employee not found")
    raise EmployeeNotFoundError("Employee Not Found")

  return{
    "employee_id":employee_id,
    "user_message":message,
    "response":"Hello! How can I help you with your HR queries?"
    }