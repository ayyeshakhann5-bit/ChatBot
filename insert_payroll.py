from app.database.database import SessionLocal
from app.models.payroll import Payroll


db=SessionLocal()

try:
  payroll=Payroll(
    payroll_id=1,
    employee_id=101,
    month="January",
    year=2023,
    basic_salary=50000.0,
    allowances=8000.0,
    deductions=2000.0,
    net_salary=58000.0
  )
  db.add(payroll)
  db.commit()
  print("Payroll record created Successfully!!")
except Exception as e:
  print("Error : ",e)  
  
finally:
  db.close()  
  