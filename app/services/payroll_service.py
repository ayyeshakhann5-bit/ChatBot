from app.database.database import SessionLocal
from app.models.payroll import Payroll
from app.services.exceptions import PayrollNotFound
from fastapi import Depends

def get_payroll(payroll_id:int):
  db=SessionLocal()
  try:
    payrolls=db.query(Payroll).filter(
      Payroll.payroll_id==payroll_id,
    ).all()
    
    return [
      {
     "payroll_id":allPayroll.payroll_id,
    "employee_id":allPayroll.employee_id,
    "month":allPayroll.month,
    "year":allPayroll.year,
    "basic_salary":allPayroll.basic_salary,
    "allowances":allPayroll.allowances,
    "deductions":allPayroll.deductions,
    "net_salary":allPayroll.net_salary        
      }
      for allPayroll in payrolls
    ]
  finally:
    db.close()  

def get_payroll_details(payroll_id:int,employee_id:int):
  
  db=SessionLocal()
  try:
      payroll=db.query(Payroll).filter(
     Payroll.payroll_id==payroll_id,   
    Payroll.employee_id==employee_id
  ).first()
  
      if payroll is None:
       raise PayrollNotFound("Payroll record not found")
  
      return{
     "payroll_id":payroll.payroll_id,
    "employee_id":payroll.employee_id,
    "month":payroll.month,
    "year":payroll.year,
    "basic_salary":payroll.basic_salary,
    "allowances":payroll.allowances,
    "deductions":payroll.deductions,
    "net_salary":payroll.net_salary
  }
  finally:
    db.close()
  
