from app.database.database import SessionLocal
from app.models.conversation import Conversation

db=SessionLocal()

try:
  conversation_active=db.query(Conversation).filter(
    Conversation.is_active==True
  ).all()
  
  for conv in conversation_active:
    print("Conversation ID:", conv.conversation_id)
    print("Employee ID:", conv.employee_id)
    print("Created At:", conv.created_at)
    print("Active Status:", conv.is_active)
    
except Exception as e:
    print("Error:", e)    
  
finally:
  db.close()  