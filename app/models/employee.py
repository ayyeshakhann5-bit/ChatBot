from sqlalchemy import Column, Integer, String
from app.database.database import Base

class Employee(Base):
  __tablename__="employees"
  employee_id=Column(Integer,primary_key=True)
  name=Column(String(100),nullable=False)
  email=Column(String(150),unique=True,nullable=False)
  department=Column(String(100),nullable=True)