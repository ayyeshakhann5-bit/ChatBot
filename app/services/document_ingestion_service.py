from app.models.document_chunk import DocumentChunk
from sqlalchemy import func

def deactivate_old_chunks(db,document_name):
  try:
    updated_count=db.query(DocumentChunk).filter(
    DocumentChunk.document_name==document_name,
    DocumentChunk.is_active==True
    ).update(
    {"is_active":False},
     synchronize_session=False
     )
    

    return updated_count

  except Exception:
    raise
  
def get_next_version(db,document_name):
  try:
      latest_version=db.query(func.max(DocumentChunk.version)).filter(
      DocumentChunk.document_name==document_name
      ).scalar() 
      
      if latest_version is None:
        return 1
      else:
        return latest_version+1
    
  except Exception:
    raise   
      
def save_document_chunks(db,document_name,chunk_text,embedding,version):
  if len(chunk_text) != len(embedding):
    raise ValueError("Chunks and embeddings count mismatch")
  inserted_count=0
  for chunk,embed in zip(chunk_text,embedding):
    document=DocumentChunk(
      document_name=document_name,
          chunk_text=chunk,
          embedding=embed,
          version=version,
          is_active=True
    )
    db.add(document)
    inserted_count+=1
  return inserted_count  

def ingest_document(db,document_name,chunks,embeddings):
  try:
    version=get_next_version(db,document_name)
    deactivate_old_chunks(db,document_name)
    inserted_count=save_document_chunks(
      db,
      document_name,
      chunks,
      embeddings,
      version
    )
    db.commit()
    return{
      "document_name":document_name,
      "version":version,
      "chunks_inserted":inserted_count,
      "status":"success"
    }
  except Exception:
    db.rollback()
    raise  
          
  
      
  


