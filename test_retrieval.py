from app.services.retrieval_service import search_similar_chunks

question = "How many weeks of maternity leave are available?"

results = search_similar_chunks(question)

for chunk in results:
    print("Retrieved Context:")
    print(chunk)
    print("-------------------")