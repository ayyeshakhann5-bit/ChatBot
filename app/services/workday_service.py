import httpx
import os
import time
from dotenv import load_dotenv
from app.services.exceptions import WorkdayAuthenticationError,WorkdayServiceUnavailableError,WorkdayAPIError
import logging
from app.schemas.chat_schema import WorkdayPayrollResponse
from pydantic import ValidationError
from tenacity import retry,stop_after_attempt,wait_fixed,retry_if_exception,before_sleep_log
logger=logging.getLogger(__name__)
load_dotenv()

WORKDAY_API_URL = os.getenv("WORKDAY_API_URL")
WORKDAY_API_KEY = os.getenv("WORKDAY_API_KEY")

if not WORKDAY_API_URL or not WORKDAY_API_KEY:
    raise RuntimeError(
        "Workday API URL or API key is missing from environment variables"
    )
def is_retryable_error(exc):
  return(
    isinstance(exc,httpx.RequestError) or (isinstance(exc,httpx.HTTPStatusError) and exc.response.status_code>=500)
  )    
@retry(
  stop=stop_after_attempt(3),
  wait=wait_fixed(2),
  retry=retry_if_exception(is_retryable_error),
  before_sleep=before_sleep_log(logger,logging.WARNING),
  reraise=True
)
def make_workday_request(url,headers):
  start_time=time.perf_counter()
  response=httpx.get(url,headers=headers,timeout=10)
  response.raise_for_status()
  execution_time=time.perf_counter()-start_time
  logger.info(
    f"Workday API execution time:{execution_time:.2f} seconds"
  )
  return response

def get_workday_payroll(employee_id:int):
  url=f"{WORKDAY_API_URL}/workday/payroll/{employee_id}"
  try:
    start_time=time.perf_counter()
    headers={
      "x-api-key":WORKDAY_API_KEY
    }
    response=make_workday_request(url,headers)
    total_time=time.perf_counter()-start_time
    
    logger.info(
      f"Total Workday request duration:{total_time:.2f} seconds"
    )
    try:
      
      payroll=WorkdayPayrollResponse.model_validate(response.json())
      logger.info(
      f"Successfully retrieved payroll for employee_id: {employee_id}"
      )
    
      return payroll.model_dump()
    
    except ValidationError as e:
      logger.error(f"Invalid Workday payroll response: {e}")
      raise WorkdayAPIError("Workday returned an invalid payroll response.")
      
  
  except httpx.HTTPStatusError as e:
    if e.response.status_code==404:
      logging.warning(
        f"Payroll not found for employee_id:{employee_id}"
      )
      return None
    
    elif e.response.status_code==401:
      logger.error("Workday authentication failed. Check API key..")
      raise WorkdayAuthenticationError(
            "Workday authentication failed. Check API key."
        )
    else:
      logger.error(f"Workday API returned status:{e.response.status_code}")
      raise WorkdayAPIError(f"Workday API returned status:{e.response.status_code}")
  
  except httpx.TimeoutException:
    logger.error(f"Workday API timeout for employee_id:{employee_id}")
    raise WorkdayServiceUnavailableError(
        "Workday API request timed out. Please try again later."
    )
  except httpx.RequestError:
    logger.error("Workday Connection Failed.")
    raise WorkdayServiceUnavailableError(
          "Unable to connect to Workday API. Please try again later."
      )
      