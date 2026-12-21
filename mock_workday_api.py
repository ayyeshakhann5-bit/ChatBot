from fastapi import FastAPI,HTTPException,Header
app = FastAPI(title="Mock Workday API")
import time
WORKDAY_API_KEY = "workday-secret-123"

# Sample payroll data
payroll_data = {
    101: {
        "employee_id": 101,
        "employee_name": "Ayesha",
        "monthly_salary": 75000,
        "currency": "INR"
    },
    102: {
        "employee_id": 102,
        "employee_name": "khan",
        "monthly_salary": "85000",
        "currency": "INR"
    },
    103: {
        "employee_id": 103,
        "employee_name": "test2",
        "monthly_salary": 83000,
        "currency": "INR"
    }
}

@app.get("/workday/payroll/{employee_id}")
def get_employee_payroll(employee_id: int,x_api_key:str=Header(None)):
  if x_api_key!=WORKDAY_API_KEY:
      raise HTTPException(
          status_code=401,
          detail="Invalid API Key"
      )  
  payroll=payroll_data.get(employee_id)
  
  if payroll is None:
     raise HTTPException(
      status_code=404,
      detail="Employee payroll not found"
    )
    
  return payroll  

@app.get("/workday/test-error")
def test_error():
    raise HTTPException(
        status_code=500,
        detail="Simulated Workday server error"
    ) 
    
@app.get("/workday/test-timeout")    
def test_timeout():
    time.sleep(8)
    return {"message":"Workday Responded"}

