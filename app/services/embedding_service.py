from google import genai

client=genai.Client()

def generate_embedding(text:str):
  response=client.models.embed_content(
    model="gemini-embedding-001",
    contents=text
  )
  
  return response.embeddings[0].values


def generate_chunk_embeddings(chunks:list[str]):
  embeddings=[]
  for chunk in chunks:
    embedding=generate_embedding(chunk)
    embeddings.append(embedding)
    
  return embeddings
  