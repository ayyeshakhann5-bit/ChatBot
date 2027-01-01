import pymupdf
from app.services.embedding_service import generate_chunk_embeddings
from app.services.document_storage_service import store_document_chunks
from app.services.document_ingestion_service import ingest_document
from app.database.database import SessionLocal

def extract_text_from_pdf(file_path:str):
  document=pymupdf.open(file_path)
  try:
    extracted_text=""
  
    for page in document:
      extracted_text+=page.get_text() + "\n"
    return extracted_text
  finally:
    document.close()
  
def chunk_text(text:str,chunk_size:int=500,overlap:int=100):
  if chunk_size<=0 or overlap<0 or overlap>=chunk_size:
    raise ValueError("Invalid Chunk size or overlap")
  chunks=[]
  start=0
  
  while start<len(text):
    end=start+chunk_size
    chunk=text[start:end]
    chunks.append(chunk)
    start=end-overlap
  return chunks    

def process_document(file_path:str):
  #extract text
  text=extract_text_from_pdf(file_path)
  
  if not text.strip():
    raise ValueError("PDF contains no extractable text")
  
  #create chunks
  chunks=chunk_text(text)
  
  #Generate Embeddings
  embeddings=generate_chunk_embeddings(chunks)
  
  if len(chunks)!=len(embeddings):
    raise ValueError("Chunk and embedding counts do not match")
  
  #store chunks and embeddings in postgresql
  document_name=file_path.split("/")[-1]
  
  db=SessionLocal()
  try:
    result=ingest_document(
      db,
      document_name,
      chunks,
      embeddings
    )
    return{
    "total_chunks":len(chunks),
    "total_embeddings":len(embeddings),
    **result
    }
  finally:
    db.close()
      