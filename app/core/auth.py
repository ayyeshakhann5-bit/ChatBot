from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends,HTTPException,status
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from app.core.security import decode_access_token
from app.database.database import SessionLocal
from app.models.employee import Employee

security=HTTPBearer()
oauth2_scheme=OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_employee(credentials:HTTPAuthorizationCredentials=Depends(security)):
  token=credentials.credentials
  payload=decode_access_token(token)
  
  if payload is None:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="Invalid or expired token",
      headers={"WWW-Authenticate":"Bearer"}
    )
  employee_id=payload.get("sub")
  
  if employee_id is None:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="Invalid Token Payload"
    )  
    
  return int(employee_id)  

def get_current_hr_admin(credentials:HTTPAuthorizationCredentials=Depends(security)):

  token=credentials.credentials
  payload=decode_access_token(token)
  
  if payload is None:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="Invalid or expired token",
      headers={"WWW-Authenticate":"Bearer"}
    )
    
  employee_id=payload.get("sub")
  role=payload.get("role")
  
  if employee_id is None:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="Invalid Token Payload"
    )  
  
  try:
    employee_id=int(employee_id)
  except (ValueError,TypeError):
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="Invalid Employee ID in token"
    )
      
    
  db=SessionLocal()
  try:
    employee=db.query(Employee).filter(
      Employee.employee_id==int(employee_id)
    ).first()
    if employee_id is None:
       raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="Invalid Token Payload"
    ) 
       
    if employee.role!="hr_admin":
      raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="HR admin access required"
      )
              
    
    return employee.employee_id
  
  finally:
    db.close()


  
      
  