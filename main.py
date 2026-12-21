from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse
from app.services.exceptions import EmployeeNotFoundError,HRCaseNotFoundError,PayrollNotFound,ChatServiceError,WorkdayAuthenticationError,WorkdayServiceUnavailableError,WorkdayAPIError
from app.routes.health_router import router as health_router
from app.routes.chat import router
from app.routes.auth_router import router as auth_router
import logging
import time

logging.basicConfig(level=logging.INFO)
logger=logging.getLogger(__name__)



app=FastAPI(
  title=  "Enterprise HR Chatbot",
  description="AI-powered HR Employee Support API"
)

@app.middleware("http")
async def log_requests(request:Request,call_next):
  start_time=time.time()
  logger.info(f"Request Received:{request.method} {request.url.path}")
  
  response=await call_next(request)
  
  process_time=time.time()-start_time
  
  logger.info(f"Response status:{response.status_code},"
              f"Time:{process_time:.4f} seconds")
  
  return response

@app.exception_handler(EmployeeNotFoundError)
async def employee_not_found(
  request:Request,
  exc:EmployeeNotFoundError
):
  return JSONResponse(
    status_code=404,
    content={"detail":str(exc)}
  )
  
@app.exception_handler(HRCaseNotFoundError)  
async def hr_case_not_found(
  request:Request,
  exc:HRCaseNotFoundError
):
  return JSONResponse(
    status_code=404,
    content={"details":str(exc)}
  )
  
@app.exception_handler(PayrollNotFound)  
async def payroll_not_found(
  request:Request,
  exc:PayrollNotFound
):
  return JSONResponse(
    status_code=404,
    content={"details":str(exc)}
  )  
@app.exception_handler(ChatServiceError)  
async def chat_service_not_found(
  request:Request,
  exc:ChatServiceError
):
  return JSONResponse(
    status_code=404,
    content={"details":str(exc)}
  )   
@app.exception_handler(WorkdayAuthenticationError)  
async def chat_service_not_found(
  request:Request,
  exc:WorkdayAuthenticationError
):
  return JSONResponse(
    status_code=502,
    content={"details":str(exc)}
  )    
  
@app.exception_handler(WorkdayServiceUnavailableError)  
async def chat_service_not_found(
  request:Request,
  exc:WorkdayServiceUnavailableError
):
  return JSONResponse(
    status_code=503,
    content={"details":str(exc)}
  )      
  
@app.exception_handler(WorkdayAPIError)  
async def chat_service_not_found(
  request:Request,
  exc:WorkdayAPIError
):
  return JSONResponse(
    status_code=504,
    content={"details":str(exc)}
  )    
   

app.include_router(router)
app.include_router(health_router)
app.include_router(auth_router)






  

