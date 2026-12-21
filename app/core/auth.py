from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends,HTTPException,status
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from app.core.security import decode_access_token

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