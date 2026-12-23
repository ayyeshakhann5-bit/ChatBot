from datetime import datetime
from typing import Optional,Literal

from pydantic import BaseModel,Field,ConfigDict,field_validator

class ChatRequest(BaseModel):
  employee_id:int=Field(gt=0)
  message:str=Field(min_length=1,max_length=500,stripe_whitespace=True)
  conversation_id: str=Field(min_length=1)
  
  @field_validator("message")
  @classmethod
  def validate_message(cls,value):
    if not any(char.isalnum() for char in value):
      raise ValueError("Message must contain letter or numbers.")
    return value
  
  
  
class ChatResponse(BaseModel):
  employee_id:int
  user_message:str
  response:str
  
class EmployeeProfileResponse(BaseModel):
  model_config=ConfigDict(from_attributes=True)
  employee_id:int
  name:str
  email:str
  department:Optional[str]=None  
  
class HRCaseResponse(BaseModel):
  case_id:int
  employee_id:int
  subject:str
  description:str
  status:str  
  
class UpdateHRCaseStatusRequest(BaseModel):
  new_status:Literal["Open", "In Progress", "Closed"]
  
  
class PayrollResponse(BaseModel):
  payroll_id:int
  employee_id:int
  month:Literal["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
  year:int
  basic_salary:float
  allowances:float
  deductions:float  
  net_salary:float  
  
class ConversationResponse(BaseModel):
  conversation_id:str
  employee_id:int
  created_at:datetime
  is_active:bool  
  
class ConversationMessageResponse(BaseModel):
  message_id:int
  conversation_id:str
  sender:str
  message_text:str
  created_at:datetime  
  
class WorkdayPayrollResponse(BaseModel):
    employee_id: int = Field(gt=0)
    employee_name: str
    monthly_salary: float = Field(ge=0)
    currency: str  
    
class AuthenticatedChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=500)
    conversation_id: str | None = None    
    
    @field_validator("message")
    @classmethod
    def validate_message(cls,value):
      if not value.strip():
        raise ValueError("Message cannot be empty")
      
      return value