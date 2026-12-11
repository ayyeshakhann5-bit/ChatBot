from app.models.employee import Employee
from app.database.database import SessionLocal

db=SessionLocal()

try:
  employees=db.query(Employee).all()
  
  for employee in employees:
    print("Employee Id: ",employee.employee_id)
    print("Name: ",employee.name)
    print("Email: ",employee.email)
    print("Department: ",employee.department)
    
  
finally:
  db.close()      
    
  
  