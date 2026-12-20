from app.services.workday_service import get_workday_payroll

result=get_workday_payroll(999)

print("WORKDAY API RESPONSE")
print(result)