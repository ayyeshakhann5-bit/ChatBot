from app.database.database import SessionLocal
from app.models.employee import Employee

db=SessionLocal()

try:
  employee=Employee(
    employee_id=103,
    name="test2",
    email="test2@gmail.com",
    department="IT"
  )
  
  db.add(employee)
  
  db.commit()
  
  print("Employee inserted successfully!")
  
except Exception as e:
  db.rollback()
  print("Error: ",e)
  
finally:
  db.close()    