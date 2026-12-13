from app.database.database import SessionLocal
from app.models.conversation import Conversation
from app.models.employee import Employee


db=SessionLocal()

try:
  conversation=Conversation(
    employee_id=103,
    is_active=True
  )
  db.add(conversation)
  db.commit()
  db.refresh(conversation)
  print("Conversation record created Successfully!!")
except Exception as e:
  print("Error : ",e)  
  
finally:
  db.close()  
  