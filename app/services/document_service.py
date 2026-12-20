import pymupdf
from app.services.embedding_service import generate_chunk_embeddings
from app.services.document_storage_service import store_document_chunks

def extract_text_from_pdf(file_path:str):
  document=pymupdf.open(file_path)
  extracted_text=""
  
  for page in document:
    extracted_text+=page.get_text() + "\n"
    
    document.close()
    
    return extracted_text
  
def chunk_text(text:str,chunk_size:int=500,overlap:int=100):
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
  
  #create chunks
  chunks=chunk_text(text)
  
  #Generate Embeddings
  embeddings=generate_chunk_embeddings(chunks)
  
  #store chunks and embeddings in postgresql
  document_name=file_path.split("/")[-1]
  
  stored_count=store_document_chunks(
    document_name,
    chunks,
    embeddings
  )
  return{
    "total_chunks":len(chunks),
    "total_embeddings":len(embeddings),
    "stored_chunks":stored_count
  }