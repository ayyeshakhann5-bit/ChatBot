from app.database.database import SessionLocal
from app.models.employee import Employee
from app.services.exceptions import EmployeeNotFoundError


def get_employee_profile(employee_id:int):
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
      
