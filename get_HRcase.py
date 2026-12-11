from app.database.database import SessionLocal
from app.models.hr_case import HRCase

db=SessionLocal()

try:
  hrcases=db.query(HRCase).all()
  
  for hrcase in hrcases:
    print("Case ID: ",hrcase.case_id)
    print("Employee ID: ",hrcase.employee_id)
    print("Subject: ",hrcase.subject)
    print("description: ",hrcase.description)
    print("Status: ",hrcase.status)
    
finally:
  db.close()    