from app.services.chat_service import process_chat
from app.services.exceptions import EmployeeNotFoundError

try:
  result=process_chat(101,"Hello")
  print("Success",result)
  
except EmployeeNotFoundError as e:
  print("Error: ",e)
  
try:
  result=process_chat(999,"Hello")
  print("Success",result)
  
except EmployeeNotFoundError as e:
  print("Error: ",e)  
  