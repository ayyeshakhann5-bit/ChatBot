from app.services.conversation_context_service import get_conversation_context
from app.services.exceptions import ConversationMessageNotFound
try:
  result=get_conversation_context("da6e58d0-7f12-4633-99b3-da093b1022e5")
  for message in result:
    print("Sender:",message.sender)
    print("Message text:",message.message_text)
    print("Created_at:",message.created_at)
  
except ConversationMessageNotFound as e:
  print("Error: ",e)
  
try:
  result=get_conversation_context("82dd5769-a10a-4eb4-82cc-5dc40685b262")
  print("Success",result)
  
except ConversationMessageNotFound as e:
  print("Error: ",e)  