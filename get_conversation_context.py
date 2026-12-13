from app.database.database import SessionLocal
from app.models.conversation_messages import ConversationMessages
from sqlalchemy import desc

db=SessionLocal()
conversation_id="da6e58d0-7f12-4633-99b3-da093b1022e5"
try:
  context=db.query(ConversationMessages).filter(
    ConversationMessages.conversation_id==conversation_id
  ).order_by(desc(ConversationMessages.created_at)).limit(10).all()
  
  context.reverse()
  
  for convo_context in context:
    print("Sender Message:",convo_context.sender)
    print("Message text:",convo_context.message_text)
    print("Created at:",convo_context.created_at)
    
    
finally:
  db.close()    
  