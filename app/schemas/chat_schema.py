from pydantic import BaseModel,Field

class ChatRequest(BaseModel):
  employee_id:int=Field(gt=0)
  message:str=Field(min_length=1,max_length=500)
  
class ChatResponse(BaseModel):
  employee_id:int
  user_message:str
  response:str