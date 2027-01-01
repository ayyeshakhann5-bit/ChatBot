from sqlalchemy import Column, Integer, Text,Boolean,DateTime,func
from pgvector.sqlalchemy import Vector
from app.database.database import Base

class DocumentChunk(Base):
    __tablename__ = "document_chunks"

    chunk_id = Column(Integer, primary_key=True, index=True)
    document_name = Column(Text, nullable=False)
    chunk_text = Column(Text, nullable=False)
    embedding = Column(Vector(3072), nullable=False)
    version=Column(Integer,nullable=False,default=1)
    is_active=Column(Boolean,nullable=False,default=True)
    created_at=Column(DateTime(timezone=True),nullable=False,server_default=func.now())