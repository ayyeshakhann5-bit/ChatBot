from app.models.conversation_messages import ConversationMessages
from app.database.database import SessionLocal

db=SessionLocal()

try:
  conversation_messages=db.query(ConversationMessages).all()
  
  for conversation_message in conversation_messages:
    print("Message Id: ",conversation_message.message_id)
    print("Conversation Id: ",conversation_message.conversation_id)
    print("Sender: ",conversation_message.sender)
    print("Message Text: ",conversation_message.message_text)
    print("Created At: ",conversation_message.created_at)

finally:
  db.close()      
    
  
  