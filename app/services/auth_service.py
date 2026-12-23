from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.core.security import verify_password,create_access_token

def authenticate_employee(db:Session,email:str,passord:str):
  employee=db.query(Employee).filter(
    Employee.email==email
  ).first()
  
  if not employee or not employee.password_hash:
    return None
  
  if not verify_password(passord,employee.password_hash):
    return None
  
  access_token=create_access_token(
    {"sub":str(employee.employee_id),
     "role":employee.role}
  )
  
  return{
    "access_token":access_token,
    "token_type":"bearer"
  }