from fastapi import FastAPI
from pydantic import BaseModel,Field

app=FastAPI()

class ChatRequest(BaseModel):
  employee_id:int=Field(gt=0)
  message:str=Field(min_length=1,max_length=500)
  
class ChatResponse(BaseModel):
  employee_id:int
  user_message:str
  response:str
  

@app.post("/chat",response_model=ChatResponse)
def chat(data:ChatRequest):
  return {
    "employee_id":data.employee_id,
    "user_message":data.message,
    "response":"Hello! How can I help you with your HR queries?"
   
  }