from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from app.database.database import SessionLocal
from app.schemas.auth_schema import TokenResponse,LoginRequest
from app.services.auth_service import authenticate_employee
from app.core.auth import get_current_employee
from app.models.employee import Employee
router=APIRouter(prefix="/auth",tags=["Authentication"])

def get_db():
  db=SessionLocal()
  try:
    yield db
  finally:
    db.close()
    
@router.post("/auth",response_model=TokenResponse)

def login(request:LoginRequest,db:Session=Depends(get_db)):
  token=authenticate_employee(db,request.email,request.password)
  
  if not token:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="Invalid email or password"
    )
    
  return token  

@router.get("/me")
def get_my_profile(employee_id:int=Depends(get_current_employee),db:Session=Depends(get_db)):
  employee=db.query(Employee).filter(
    Employee.employee_id==employee_id
  ).first()
  
  if not employee:
    raise HTTPException(
      status_code=404,
      detail="Employee Not Found"
    )
    
  return {
        "employee_id": employee.employee_id,
        "name": employee.name,
        "email": employee.email,
        "department": employee.department
    }
        