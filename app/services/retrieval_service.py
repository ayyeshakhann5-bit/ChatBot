from app.services.embedding_service import generate_embedding
from app.database.database import SessionLocal
from app.models.document_chunk import DocumentChunk

def search_similar_chunks(question:str):
  query_embedding=generate_embedding(question)
  db=SessionLocal()
  try:
    results=(
      db.query(DocumentChunk,DocumentChunk.embedding.cosine_distance(query_embedding).label("distance")).filter(
        DocumentChunk.embedding.cosine_distance(query_embedding)<0.5).order_by("distance").limit(5).all()
    )
    
    return [result.chunk_text for result,distance in results]
  
  finally:
   db.close()