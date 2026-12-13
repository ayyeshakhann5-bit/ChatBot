from app.database.database import SessionLocal
from app.models.conversation import Conversation

db=SessionLocal()

try:
  conversations=db.query(Conversation).all()
  
  for conversation in conversations:
    print("Conversation ID: ",conversation.conversation_id)
    print("Employee ID: ",conversation.employee_id)
    print("Created At: ",conversation.created_at)
    print("Is Active: ",conversation.is_active)
    
finally:
  db.close()    