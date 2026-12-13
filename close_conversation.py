from app.database.database import SessionLocal
from app.models.conversation import Conversation
from app.services.exceptions import ConversationNotFound

db=SessionLocal()
conversation_id = "da6e58d0-7f12-4633-99b3-da093b1022e5"

try:
  conversation=db.query(Conversation).filter(
    Conversation.conversation_id==conversation_id
  ).first()
  
  if conversation is None:
    raise ConversationNotFound("Conversation Not Found")
  else:
    conversation.is_active=False
    
    db.commit()
    db.refresh(conversation)
    print("Conversation closed successfully!")
    print("Active Status:", conversation.is_active)
except Exception as e:
    db.rollback()
    print("Error:", e)    
    
finally:
  db.close()    