from app.database.database import SessionLocal
from app.models.document_chunk import DocumentChunk

def store_document_chunks(document_name:str,chunks:list,embeddings:list):
  print("Chunks received:", len(chunks))
  print("Embeddings received:", len(embeddings))
  db=SessionLocal()
  records=[]
  try:
    if len(chunks)!=len(embeddings):
      raise ValueError("Chunks and embeddings count must match")
    
    for chunk,embedding in zip(chunks,embeddings):
      record=DocumentChunk(
        document_name=document_name,
        chunk_text=chunk,
        embedding=embedding
      )
      
      records.append(record)
    print("Records created:", len(records))  
      
    db.add_all(records)
    db.commit()
    print("Database commit successful")
    print("Records submitted:", len(records))
      
    return len(records)
    
  except Exception:
    db.rollback()
    raise
  
  finally:
    db.close()