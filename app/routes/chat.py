from fastapi import APIRouter,Depends,HTTPException
from app.schemas.chat_schema import ChatResponse,ChatRequest, ConversationResponse,EmployeeProfileResponse,HRCaseResponse,UpdateHRCaseStatusRequest,PayrollResponse,ConversationMessageResponse,AuthenticatedChatRequest
from app.services.chat_service import process_chat
from app.services.employee_service import get_employee_profile
from app.services.hr_case_service import get_hr_case_details,update_hr_case_status
from app.services.payroll_service import get_payroll_details
from app.services.conversation_service import get_conversation_details
from app.services.conversation_message_service import get_conversation_messages
from app.core.auth import get_current_employee,get_current_hr_admin

router=APIRouter()


@router.post("/chat",response_model=ChatResponse)
def chat(request:AuthenticatedChatRequest,employee_id:int=Depends(get_current_employee)):
  return process_chat(
    employee_id=employee_id,
    message=request.message,
    conversation_id=request.conversation_id
  )
  
@router.get("/employee/{employee_id}",response_model=EmployeeProfileResponse)  
def employee_profile(employee_id:int=Depends(get_current_employee)):
  return get_employee_profile(
    employee_id=employee_id
  )
  
@router.get("/HRCase/{case_id}",response_model=HRCaseResponse)  
def hr_case_details(case_id:int,employee_id:int=Depends(get_current_employee)):
  return get_hr_case_details(case_id=case_id,employee_id=employee_id)


  
@router.put("/update_status")
def update_status(case_id:int,request:UpdateHRCaseStatusRequest,employee_id:int=Depends(get_current_hr_admin)):
  return update_hr_case_status(
    case_id=case_id,
    new_status=request.new_status
  )
  
@router.get("/payroll",response_model=PayrollResponse)
def payroll_details(payroll_id:int,employee_id:int=Depends(get_current_employee)):
  return get_payroll_details(
    payroll_id=payroll_id,
    employee_id=employee_id
  )
  
@router.get("/conversation/{conversation_id}",response_model=ConversationResponse)
def conversation_details(conversation_id:str,employee_id:int=Depends(get_current_employee)):

  return get_conversation_details(
    conversation_id=conversation_id,
    employee_id=employee_id
  )  
  
@router.get("/conversation/{conversation_id}/messages",response_model=list[ConversationMessageResponse])
def conversation_messages(conversation_id:str,employee_id:int=Depends(get_current_employee)):
  return get_conversation_messages(
    conversation_id=conversation_id,
    employee_id=employee_id
  )  
  

  
