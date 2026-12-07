from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse
from app.services.exceptions import EmployeeNotFoundError
from app.schemas.chat_schema import ChatRequest,ChatResponse
from app.routes.chat import router

app=FastAPI(
  title=  "Enterprise HR Chatbot",
  description="AI-powered HR Employee Support API"
)

@app.exception_handler(EmployeeNotFoundError)
async def employee_not_found(
  request:Request,
  exc:EmployeeNotFoundError
):
  return JSONResponse(
    status_code=404,
    content={"detail":str(exc)}
  )
app.include_router(router)


  

