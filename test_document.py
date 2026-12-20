from app.services.document_service import extract_text_from_pdf,chunk_text,process_document
from app.services.embedding_service import generate_embedding,generate_chunk_embeddings
from google import genai
# client=genai.Client()

file_path = "documents/sample_hr_policy_for_rag.pdf"

# text=extract_text_from_pdf(file_path)

# print(text)

# chunks=chunk_text(text)
# print("Total Chunks : ",len(chunks))

# for index,chunk in enumerate(chunks):
#   print(f"\nChunk {index+1}:")
#   print(chunk)
  
# response=client.models.embed_content(
#   model="gemini-embedding-001",
#   contents="Maternity leave policy"
# )
# print(response.embeddings[0].values[:10])  

# text="Eligible employees can apply for maternity leave."
# text2="How to apply for leaves"
# embedding=generate_embedding(text)
# print("Embedding dimensions: ",len(embedding))
# print("First ten values: ",embedding[:10])

# embeddings=generate_chunk_embeddings([text,text2])
# print("Embedding dimensions: ",len(embeddings))
# print("Dimensions of first embedding:",len(embeddings[0]))
# print("First ten values: ",embeddings[0][:10])

result=process_document(file_path)

print("Total Chunks:",result["total_chunks"])
print("Total Embeddings:",result["total_embeddings"])
print("Stored chunks:",result["stored_chunks"])


