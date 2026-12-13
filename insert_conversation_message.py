from app.database.database import SessionLocal
from app.models.conversation_messages import ConversationMessages
from app.models.employee import Employee
from app.models.conversation import Conversation


db=SessionLocal()

try:
  conversation_id="6fd40003-23f5-4c60-a048-6f361e0d04b9"
  message1=ConversationMessages(
    conversation_id=conversation_id,
    sender="employee",
    message_text="what are my health benefits?"
  )
  
  message2=ConversationMessages(
    conversation_id=conversation_id,
    sender="assistant",
    message_text="your health benefits include medical insurance, dental coverage, and vision care."
  )
    
  
  db.add(message1)
  db.add(message2)
  db.commit()
  db.refresh(message1)
  db.refresh(message2)
  print("Conversation message created Successfully!!")
except Exception as e:
  print("Error : ",e)  
  
finally:
  db.close()  
  