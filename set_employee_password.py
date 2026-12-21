from app.database.database import SessionLocal
from getpass import getpass
from app.models.employee import Employee
from app.core.security import hash_password
db=SessionLocal()

try:
  email=input("Enter employee email:")
  password=getpass("Enter new Password:")
  
  employee=db.query(Employee).filter(
    Employee.email==email
  ).first()
  
  if employee is None:
    print("Employee not found")
    
  else:
    employee.password_hash=hash_password(password)
    db.commit()
    
    print("Password Updated Successfully")
    
finally:
  db.close()    