from app.database.database import SessionLocal
from app.models.employee import Employee
from sqlalchemy.orm import Session
from app.services.exceptions import EmployeeNotFoundError


def get_employee_profile(db:Session,employee_id:int):
    db=SessionLocal()
    try:
      employee=db.query(Employee).filter(
          Employee.employee_id==employee_id
        ).first()
        
      if employee is None:
           raise EmployeeNotFoundError("Employee not found")
        
      return{
          "employee_id":employee.employee_id,
          "name":employee.name,
          "email":employee.email,
          "department":employee.department
          
        }
    finally:
      db.close()
      
      
def get_all_employees():
  db=SessionLocal()
  
  try:
      all_profile=db.query(Employee).all()
      
      return[
        {
                "employee_id": employee.employee_id,
                "name": employee.name,
                "email": employee.email,
                "department": employee.department,
                "role": employee.role          
        }
        for employee in all_profile
      ]   
      
  finally:
    db.close()    
      
