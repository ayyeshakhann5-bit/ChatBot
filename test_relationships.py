from app.database.database import SessionLocal
from app.models.employee import Employee
from app.models.hr_case import HRCase
from app.models.payroll import Payroll

db = SessionLocal()

try:
  employee=db.query(Employee).filter(Employee.employee_id==101).first()
  if employee:
    print("Employee: ",employee.name)
    
    print("HR Cases")
    for case in employee.cases:
      print(case.case_id)
      
    print("Payroll Records")
    for payroll in employee.payroll_records:
      print(payroll.payroll_id)
finally:
  db.close()      