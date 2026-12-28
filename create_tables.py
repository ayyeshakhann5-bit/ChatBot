from app.database.database import engine, Base
from app.models.employee import Employee
from app.models.hr_case import HRCase
from app.models.payroll import Payroll
from app.models.conversation import Conversation
from app.models.conversation_messages import ConversationMessages
from app.models.document_chunk import DocumentChunk
from app.models.resume import Resume

Base.metadata.create_all(bind=engine)
print("Database tables created successfully!")