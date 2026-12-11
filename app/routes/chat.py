from fastapi import APIRouter
from app.schemas.chat_schema import ChatResponse,ChatRequest,EmployeeProfileResponse,HRCaseResponse
from app.services.chat_service import process_chat
from app.services.employee_service import get_employee_profile
from app.services.hr_case_service import get_hr_case_details

router=APIRouter()

@router.post("/chat",response_model=ChatResponse)
def chat(request:ChatRequest):
  return process_chat(
    employee_id=request.employee_id,
    message=request.message
  )
  
@router.get("/employee/{employee_id}",response_model=EmployeeProfileResponse)  
def employee_profile(employee_id:int):
  return get_employee_profile(
    employee_id=employee_id
  )
  
@router.get("/HRCase/{case_id}",response_model=HRCaseResponse)  
def hr_case_details(case_id:int):
  return get_hr_case_details(
    case_id=case_id
  )