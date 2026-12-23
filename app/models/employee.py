from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database.database import Base

class Employee(Base):
  __tablename__="employees"
  employee_id=Column(Integer,primary_key=True)
  name=Column(String(100),nullable=False)
  email=Column(String(150),unique=True,nullable=False)
  password_hash = Column(String(255), nullable=True)
  department=Column(String(100),nullable=True)
  role=Column(String(200),nullable=False,default="employee")
  
  cases = relationship("HRCase", back_populates="employee")  
  payroll_records = relationship(
    "Payroll",
    back_populates="employee"
)