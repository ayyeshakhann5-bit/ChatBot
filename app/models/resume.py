from app.database.database import Base
from sqlalchemy import (
    Column,
    Integer,
    String,
    JSON,
    Float,
    DateTime
)
from sqlalchemy.sql import func


class Resume(Base):
  __tablename__="resumes"
  id = Column(Integer, primary_key=True, index=True)

  filename = Column(String, nullable=False)

  extracted_skills = Column(JSON)

  required_skills = Column(JSON)

  matched_skills = Column(JSON)

  missing_skills = Column(JSON)

  match_percentage = Column(Float)  
  
  created_at=Column(
    DateTime,
    server_default=func.now()
  )

  