from google import genai
import logging
from app.services.exceptions import ChatServiceError
from app.core.config import settings

logger=logging.getLogger(__name__)
client=genai.Client(
  api_key=settings.GEMINI_API_KEY
)


def format_db_rows(rows):
    readable_messages=[]
    for row in rows:
      row.sender
      row.message_text
      result=f"{row.sender}:{row.message_text}"
      
      readable_messages.append(result)
      
    return "\n".join(readable_messages)

def generate_response(message:str,conversation_context,employee_data,payroll_data,hr_data,policy_context):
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
  7.If payroll_data or hr_case_data is empty,
    do not treat it as an error.

  8.If the employee asks about payroll and no payroll
  records are available, explain that no payroll
  records are currently available.

  9.If the employee asks about HR cases and no cases
  are available, explain that no HR cases are recorded.

  10.Continue answering other questions using the
  available employee information and HR policy context.
  
  11.Payroll information must come from the provided payroll_data.
  12.If payroll_data is None or empty, never guess or invent a salary.
  13.Inform the employee that payroll information is unavailable
    and ask them to contact HR.
  14.Never use previous conversation messages as a substitute
    for missing payroll records.
  15.Never expose raw Python values such as None,
  dictionaries, or internal variable names to employees.
  16.Always communicate missing information naturally.
  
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
  HR Policy Context:{policy_context}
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
  
  