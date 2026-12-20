class EmployeeNotFoundError(Exception):
  pass

class HRCaseNotFoundError(Exception):
  pass

class PayrollNotFound(Exception):
  pass

class ConversationNotFound(Exception):
  pass

class ConversationMessageNotFound(Exception):
  pass

class ChatServiceError(Exception):
  pass

class WorkdayAuthenticationError(Exception):
    pass
class WorkdayServiceUnavailableError(Exception):
    pass 
class WorkdayAPIError(Exception):
    pass   