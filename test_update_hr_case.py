from app.services.hr_case_service import update_hr_case_status
from app.services.exceptions import HRCaseNotFoundError
try:
  result=update_hr_case_status(4567,"In Progress")
  print("Success:",result)
  
except HRCaseNotFoundError as e:
  print("Error:",e)
  
try:  
  result=update_hr_case_status(999,"Closed")
  print("Success:",result)
  
except HRCaseNotFoundError as e:
  print("Error:",e)  
  
  
  
  
