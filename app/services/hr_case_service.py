from app.database.database import SessionLocal
from app.models.hr_case import HRCase
from app.services.exceptions import HRCaseNotFoundError

def get_employee_hr_cases(employee_id:int):
  db=SessionLocal()
  try:
    hrcases=db.query(HRCase).filter(
      HRCase.employee_id==employee_id
    ).all()
    
    return [
      {
                "case_id": case.case_id,
                "employee_id": case.employee_id,
                "subject": case.subject,
                "description": case.description,
                "status": case.status
      }
      for case in hrcases
    ]
  finally:
    db.close()  

def get_hr_case_details(case_id:int,employee_id:int):
  db=SessionLocal()
  try:
    hrcase=db.query(HRCase).filter(
      HRCase.case_id==case_id,
      HRCase.employee_id==employee_id
    ).first()
    
    if hrcase is None:
      raise HRCaseNotFoundError("HRCase Not Found")
      
    return{
        "case_id":hrcase.case_id,
        "employee_id":hrcase.employee_id,
        "subject":hrcase.subject,
        "description":hrcase.description,
        "status":hrcase.status
      }
      
  finally:
    db.close()    
    
def update_hr_case_status(case_id: int,new_status: str):
  db=SessionLocal()
  try:
    hrcase=db.query(HRCase).filter(
      HRCase.case_id==case_id,
    ).first()
    
    if hrcase is None:
      raise HRCaseNotFoundError("HRCase Not Found")
    
    hrcase.status=new_status
    
    db.commit()
    db.refresh(hrcase)
      
    return{
        "case_id":hrcase.case_id,
        "employee_id":hrcase.employee_id,
        "subject":hrcase.subject,
        "description":hrcase.description,
        "status":hrcase.status
      }
      
  finally:
    db.close() 
  
def get_all_hr_cases():
  db=SessionLocal()
  try:
    hrcases=db.query(HRCase).all()
    
    return[
      {
       "case_id": case.case_id,
       "employee_id": case.employee_id,
       "subject": case.subject,
       "description": case.description,
       "status": case.status
        
      }
      
      for case in hrcases
    ]
    
  finally:
    db.close()  
  
