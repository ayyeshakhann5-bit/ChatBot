import pymupdf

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
