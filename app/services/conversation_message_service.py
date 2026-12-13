from app.database.database import SessionLocal
from app.models.conversation_messages import ConversationMessages


def get_conversation_messages(conversation_id: str):
    db=SessionLocal()
    try:
      conversation_messages=db.query(ConversationMessages).filter(
          ConversationMessages.conversation_id==conversation_id
        ).order_by(
          ConversationMessages.created_at,
          ConversationMessages.message_id
        ).all()

      return [
          {
              "message_id":message.message_id,
              "conversation_id":message.conversation_id,
              "sender":message.sender,
              "message_text":message.message_text,
              "created_at":message.created_at
          }
          for message in conversation_messages
      ]
    finally:
      db.close()
      

          

      
