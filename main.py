from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse
from app.services.exceptions import EmployeeNotFoundError,HRCaseNotFoundError,PayrollNotFound,ChatServiceError,WorkdayAuthenticationError,WorkdayServiceUnavailableError,WorkdayAPIError,ConversationNotFound
from app.routes.health_router import router as health_router
from app.routes.chat import router
from app.routes.auth_router import router as auth_router
import logging
import time
from app.core.rate_limiter import limiter
from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler
from fastapi.middleware.cors import CORSMiddleware
from app.routes.image import router as image_router
from app.routes.resume import router as resume_router
from app.routes.voice import router as voice_router

logging.basicConfig(level=logging.INFO)
logger=logging.getLogger(__name__)


app=FastAPI(
  title=  "Enterprise HR Chatbot",
  description="AI-powered HR Employee Support API"
)

app.add_middleware(
  CORSMiddleware,
  allow_origins=[""],
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"]
)

app.state.limiter=limiter
print("Limiter registered:",hasattr(app.state,"limiter"))
print("App instance:",id(app))
app.add_exception_handler(
  RateLimitExceeded,
  _rate_limit_exceeded_handler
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
  
  
  
@app.exception_handler(ConversationNotFound)  
async def chat_service_not_found(
  request:Request,
  exc:ConversationNotFound 
):
  return JSONResponse(
    status_code=504,
    content={"details":str(exc)}
  )     
 


app.include_router(router)
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(image_router)
app.include_router(resume_router)
app.include_router(voice_router)






  

