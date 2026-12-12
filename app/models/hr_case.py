from sqlalchemy import Column,Integer,String,ForeignKey
from sqlalchemy.orm import relationship
from app.database.database import Base
from app.models.employee import Employee

class HRCase(Base):
  __tablename__="hr_cases"
  case_id=Column(Integer,primary_key=True,index=True)
  employee_id=Column(Integer,ForeignKey("employees.employee_id"),nullable=False)
  subject=Column(String(200),nullable=False)
  description=Column(String,nullable=False)
  status=Column(String,default="Open")
  employee = relationship(
    "Employee",
    back_populates="cases"
)
  