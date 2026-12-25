from fastapi.testclient import TestClient
from main import app

client=TestClient(app)

def test_reject_non_pdf_upload():
  response=client.post(
    "/resumes/analyze",
    files=
    {
      "file":("resume.txt","Python Docker","text/plain")
    },
    data={"job_description":"Python and Docker"},
  )
  
  print("Response:",response.json())
  assert response.status_code==400
  
def test_reject_invalid_pdf():
  response=client.post(
    "/resumes/analyze",
    files={
      "file":("broken.pdf",b"not a real pdf","application/pdf")
    },
    data={"job_description":"Python and Docker"},
  )  
  
  assert response.status_code==400

