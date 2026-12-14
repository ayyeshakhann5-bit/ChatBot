from google import genai

client=genai.Client()

def format_db_rows(rows):
    readable_messages=[]
    for row in rows:
      row.sender
      row.message_text
      result=f"{row.sender}:{row.message_text}"
      
      readable_messages.append(result)
      
    return "\n".join(readable_messages)

def generate_response(message:str,conversation_context):
  formatted_context=format_db_rows(conversation_context)
  print("========== CONVERSATION CONTEXT ==========")
  print(formatted_context)
  print("==========================================")
  prompt=f"""Previous Conversation:{formatted_context}
  Current Employee Message:{message}"""
  
  print("========== FINAL PROMPT ==========")
  print(prompt)
  print("==================================")
  response=client.models.generate_content(
  model="gemini-3.5-flash-lite",
  contents=prompt
  )
  
  return response.text
  
  