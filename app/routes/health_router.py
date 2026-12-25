from fastapi import APIRouter
import httpx
import os
from dotenv import load_dotenv
import logging
load_dotenv()
import time

logger=logging.getLogger(__name__)

router=APIRouter(prefix="/health",tags=["Health"])

WORKDAY_API_URL=os.getenv("WORKDAY_API_URL")

@router.get("/workday")
def check_workday_health():
  start_time=time.perf_counter()
  try:
    response=httpx.get(
      f"{WORKDAY_API_URL}/docs",
      timeout=5
    )
    
    response.raise_for_status()
    
    response_time=time.perf_counter()-start_time
    
    logger.info(
      f"Workday health check response time:{response_time:.2f} seconds"
    )
    return{
      "service":"workday",
      "status":"healthy",
      "response_time_seconds":round(response_time,2)
    }
  except httpx.TimeoutException:
    logger.error("Workday health check timed out")
    return{
      "service":"Workday",
      "status":"unavailable",
      "reason":"Request Timeout"      
    }      
  except httpx.RequestError:
    logger.error("Unable to connect to Workday")
    return{
      "service":"Workday",
      "status":"unavailable",
      "reason":"Connection Failed"
    }
    
  except httpx.HTTPStatusError as exc:
    logger.error(f"Workday returned HTTP {exc.response.status_code}")  
    return{
        "service": "workday",
        "status": "unavailable",
        "reason": "External service returned an error"      
    }   
    
 