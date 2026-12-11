from app.database.database import SessionLocal
from app.models.employee import Employee
from app.models.hr_case import HRCase

db=SessionLocal()

try:
  hrcase=HRCase(
    case_id=4567,
    employee_id=101,
    subject="My salary not credited",
    description="Since 2 months,my salary not credited",
    status="Open",
  )
  
  db.add(hrcase)
  db.commit()
  
  print("HR Case created Successfully!!")
  
except Exception as e:
  print("Error : ",e)  
  
finally:
  db.close()  
  