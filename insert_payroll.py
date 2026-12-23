from app.database.database import SessionLocal
from app.models.payroll import Payroll


db=SessionLocal()

try:
  payroll=Payroll(
    payroll_id=3,
    employee_id=102,
    month="March",
    year=2026,
    basic_salary=90000.0,
    allowances=4000.0,
    deductions=2000.0,
    net_salary=92000.0
  )
  db.add(payroll)
  db.commit()
  print("Payroll record created Successfully!!")
except Exception as e:
  print("Error : ",e)  
  
finally:
  db.close()  
  