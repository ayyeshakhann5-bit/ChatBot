from app.services.chat_service import process_chat
from app.services.exceptions import EmployeeNotFoundError,ConversationNotFound

try:
  result=process_chat(101,"What is my sick leave balance now?","da6e58d0-7f12-4633-99b3-da093b1022e5")
  print("Success",result)
  
except EmployeeNotFoundError as e:
  print("Error: ",e)
  
try:
  result=process_chat(101,"What is my basic salary","6fd40003-23f5-4c60-a048-6f361e0d04b9")
  print("Success",result)
  
# except EmployeeNotFoundError as e:
#   print("Error: ",e)  
  
except ConversationNotFound as e:
  print("Error: ",e)  
  
try:
  result=process_chat(103,"what is my deductions per month","82dd5769-a10a-4eb4-82cc-5dc40685b262")
  print("Success",result)
  
# except EmployeeNotFoundError as e:
#   print("Error: ",e)

except ConversationNotFound as e:
  print("Error: ",e)