from pypdf import PdfReader
from io import BytesIO
import re
from app.database.database import SessionLocal

def extract_resume_text(pdf_path:str) ->str:
  db=SessionLocal
  reader=PdfReader(pdf_path)
  pages=[]
  
  for page in reader.pages:
    text=page.extract_text() or ""
    pages.append(text)
    
    return "\n".join(pages).strip()

def extract_resume_from_bytes(pdf_bytes:bytes) ->str:
  reader=PdfReader(BytesIO(pdf_bytes))  
  
  pages=[
    page.extract_text() or ""
    for page in reader.pages
  ]
  
  return "\n".join(pages).strip()

def extract_skills(text:str) ->list[str]:
  known_skills=[
         "Python", "FastAPI", "SQL", "PostgreSQL",
        "Docker", "Pandas", "NumPy", "LangChain"
  ]  
  
  return[
    skill for skill in known_skills
    if re.search(
      rf"\b{re.escape(skill)}\b",
      text,
      flags=re.IGNORECASE,
    )
  ]
  
def match_skills(
  resume_text:str,
  job_description:str,
)->dict:
  resume_skills=extract_skills(resume_text)
  required_skills=extract_skills(job_description)
  
  matched=[
    skill for skill in required_skills
    if skill in resume_skills
  ]
  
  missing=[
    skill for skill in required_skills
    if skill not in resume_skills
  ]
  
  score=(
    round(len(matched)/len(required_skills)*100,2)
    if required_skills else None
  )
  
  return {
        "required_skills": required_skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "match_percentage": score,
    }
  
    