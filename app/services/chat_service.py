
from app.services.exceptions import EmployeeNotFoundError
employees={
  101:"Ayesha",
  102:"Rahul",
  103:"Harsh"
}

def process_chat(employee_id:int,message:str):
  if employee_id not in employees:
    raise EmployeeNotFoundError("Employee Not Found")

  return{
    "employee_id":employee_id,
    "user_message":message,
    "response":"Hello! How can I help you with your HR queries?"
    }