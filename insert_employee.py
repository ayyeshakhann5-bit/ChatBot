from app.database.database import SessionLocal
from app.models.employee import Employee

db=SessionLocal()

try:
  employee=Employee(
    employee_id=101,
    name="Ayesha",
    email="ayesha@gmail.com",
    department="Engineering"
  )
  
  db.add(employee)
  
  db.commit()
  
  print("Employee inserted successfully!")
  
except Exception as e:
  db.rollback()
  print("Error: ",e)
  
finally:
  db.close()    