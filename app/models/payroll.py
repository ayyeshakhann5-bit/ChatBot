from sqlalchemy import Column, Integer, String,ForeignKey,Float
from sqlalchemy.orm import relationship
from app.database.database import Base
from app.models.employee import Employee

class Payroll(Base):
  __tablename__="payroll"
  payroll_id=Column(Integer,primary_key=True)
  employee_id=Column(Integer,ForeignKey("employees.employee_id"),nullable=False)
  month=Column(String(20))
  year=Column(Integer)
  basic_salary=Column(Float)
  allowances=Column(Float)
  deductions=Column(Float)
  net_salary=Column(Float)
  
  employee = relationship(
    "Employee",
    back_populates="payroll_records"
)