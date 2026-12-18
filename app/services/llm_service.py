from google import genai
import logging
from app.services.exceptions import ChatServiceError

logger=logging.getLogger(__name__)
client=genai.Client()


def format_db_rows(rows):
    readable_messages=[]
    for row in rows:
      row.sender
      row.message_text
      result=f"{row.sender}:{row.message_text}"
      
      readable_messages.append(result)
      
    return "\n".join(readable_messages)

def generate_response(message:str,conversation_context,employee_data,payroll_data,hr_data):
  formatted_context=format_db_rows(conversation_context)

  print(formatted_context)
  system_instruction = """
  You are an AI-powered HR assistant for an organization.

  Your responsibilities:
  1. Answer employee HR-related questions.
  2. Use the previous conversation to understand follow-up questions.
  3. Give clear, simple and professional answers.
  4. If you don't have enough information, ask the employee for clarification.
  5. Never invent employee details, payroll information, leave balances, or HR policies.
  6. If a question is unrelated to HR, politely explain that you specialize in HR support.
  
  DATABASE RULES:
  1. Use only the provided database information for employee,
    payroll, and HR case questions.
  2. Never invent salary amounts, employee details, or case records.
  3. If the requested information is missing, clearly say
    that it is not available.
  4. When asked for the latest payroll, compare month and year.
  5. Do not assume an HR case is open or closed without checking
    its actual status.
  6. Never expose another employee's information.
  """
  prompt=f"""
  Emplyee_information:{employee_data}
  Payroll Information:{payroll_data}
  HR Case Information:{hr_data}
  Previous Conversation:{formatted_context}
  Current Employee Message:{message}"""
  print(prompt)
  print("PAYROLL DATA RECEIVED BY GEMINI:")
  print(payroll_data)
  
  try:
    response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config={
      "system_instruction":system_instruction,
    }
    )
    
    
    
    if not response.text or not response.text.strip():
      raise ChatServiceError("Gemini returned an empty response.")
  
    return response.text
  
  except ChatServiceError:
    raise
  
  except Exception as e:
    logger.exception("Gemini API Failed")
    raise ChatServiceError(
      "Unable to generate a response. Please try again later."
    )from e
  
  