from app.database.database import engine, Base
from app.models.employee import Employee
from app.models.hr_case import HRCase
from app.models.payroll import Payroll
from app.models.conversation import Conversation

Base.metadata.create_all(bind=engine)
print("Database tables created successfully!")