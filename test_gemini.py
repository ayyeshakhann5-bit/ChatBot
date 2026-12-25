# from app.services.llm_service import generate_response

# answer=generate_response("Explain mitochondia in one sentence")
# print(answer)

from app.services.llm_service import generate_response


def test_generate_response_function_exists():
    assert callable(generate_response)