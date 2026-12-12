from app.database.database import SessionLocal
from app.models.payroll import Payroll

db=SessionLocal()

try:
  payroll=db.query(Payroll).all()
  
  for pay in payroll:
    print("Payroll ID: ",pay.payroll_id)
    print("Employee ID: ",pay.employee_id)
    print("Month: ",pay.month)
    print("Year: ",pay.year)
    print("Basic Salary: ",pay.basic_salary)
    print("Allowances: ",pay.allowances)
    print("Deductions: ",pay.deductions)
    print("Net Salary: ",pay.net_salary)
    
finally:
  db.close()    