from pypdf import PdfReader
from io import BytesIO
import re
from app.models.resume import Resume
from sqlalchemy.orm import Session

def extract_resume_text(pdf_path:str) ->str:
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
  
def save_resume_analysis(
  db:Session,
  filename:str,
  resume_text:str,
  job_description:str
):
  extracted_skills=extract_skills(resume_text)
  match_result=match_skills(
    resume_text,
    job_description
  )  
  
  resume=Resume(
    filename=filename,
    extracted_skills=extracted_skills,
    required_skills=match_result["required_skills"],
    matched_skills=match_result["matched_skills"],
    missing_skills=match_result["missing_skills"],
    match_percentage=match_result["match_percentage"]
  )
  
  try:
    db.add(resume)
    db.commit()
    db.refresh(resume)
    
    return resume
  
  except Exception:
    db.rollback()
    raise
  
    