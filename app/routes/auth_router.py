from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from app.database.database import SessionLocal
from app.schemas.auth_schema import TokenResponse,LoginRequest
from app.services.auth_service import authenticate_employee
from app.core.auth import get_current_employee,get_current_hr_admin
from app.models.employee import Employee
from app.services.workday_service import get_workday_payroll
from app.models.hr_case import HRCase
from app.services.hr_case_service import get_all_hr_cases
from app.services.employee_service import get_all_employees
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
  
@router.get("/my-payroll")
def get_my_payroll(employee_id:int=Depends(get_current_employee)):
  payroll=get_workday_payroll(employee_id)
  
  if not payroll:
    raise HTTPException(
      status_code=404,
      detail="Payroll Information not found"
    )
  return payroll   

@router.get("/my-HRCases")
def get_my_cases(employee_id:int=Depends(get_current_employee),db:Session=Depends(get_db)):
  cases=db.query(HRCase).filter(
    HRCase.employee_id==employee_id
  ).all()
  
  return cases

@router.get("/admin/hr-cases")
def admin_get_all_hr_cases(employee_id:int=Depends(get_current_employee)):
  return get_all_hr_cases()

@router.get("/admin/employee_profile")
def hr_admin_employee_profile(employee_id:int=Depends(get_current_hr_admin)):
  return get_all_employees()
  
  
  
        