from app.database.database import SessionLocal
from app.models.hr_case import HRCase
from app.services.exceptions import HRCaseNotFoundError

db=SessionLocal()

try:
  updateCase=db.query(HRCase).filter(
    HRCase.case_id==4567
  ).first()
  
  if updateCase is None:
    raise HRCaseNotFoundError("HRCase not found")
  
  updateCase.status="In progress"
  
  db.commit()
  db.refresh(updateCase)
    
  
  print("HR status updated Successfully")
  
except Exception as e:
  print("Error : ",e)    
  
finally:
  db.close()  