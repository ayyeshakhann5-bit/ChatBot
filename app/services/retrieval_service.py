from app.services.embedding_service import generate_embedding
from app.database.database import SessionLocal
from app.models.document_chunk import DocumentChunk

def search_similar_chunks(question:str):
  query_embedding=generate_embedding(question)
  db=SessionLocal()
  try:
    results=(
      db.query(DocumentChunk,DocumentChunk.embedding.cosine_distance(query_embedding).label("distance")).filter(
        DocumentChunk.is_active==True,
        DocumentChunk.embedding.cosine_distance(query_embedding)<0.5).order_by("distance").limit(5).all()
    )
    for result, distance in results:
     print(
        f"Document: {result.document_name}\n"
        f"Version: {result.version}\n"
        f"Active: {result.is_active}\n"
        f"Distance: {distance}\n"
        f"Chunk: {result.chunk_text}\n"
        f"{'-' * 60}"
    )
    return [
      {
        "chunk_text": result.chunk_text,
        "version": result.version,
        "is_active": result.is_active
      }
      for result, distance in results
    ]
  
  finally:
   db.close()