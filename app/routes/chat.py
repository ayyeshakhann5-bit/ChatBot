from fastapi import APIRouter

router=APIRouter()
from app.schemas.chat_schema import ChatResponse,ChatRequest
from app.services.chat_service import process_chat

@router.post("/chat",response_model=ChatResponse)
def chat(request:ChatRequest):
  return process_chat(
    employee_id=request.employee_id,
    message=request.message
  )