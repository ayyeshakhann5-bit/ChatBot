from fastapi import APIRouter,UploadFile,File,HTTPException,Form
from app.services.resume_service import extract_skills,extract_resume_from_bytes,match_skills
from pypdf.errors import PdfReadError
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.services.resume_service import save_resume_analysis


router=APIRouter(prefix="/resumes",tags=["Resume Analyzer"])

@router.post("/analyze")
async def analyze_resume(file:UploadFile=File(...),job_description:str=Form(...),db:Session=Depends(get_db)):
  if file.content_type!="application/pdf":
    raise HTTPException(400,"Please upload a PDF file")
  
  max_size=5*1024*1024
  pdf_bytes=await file.read(max_size+1)
  
  if len(pdf_bytes)>max_size:
    raise HTTPException(413,"Invalid PDF File")
  
  try:
    text=extract_resume_from_bytes(pdf_bytes)
  except (PdfReadError,ValueError):
    raise HTTPException(400,"Invalid PDF file")  
  
  
  if not text:
    raise HTTPException(422,"No Readable text found in PDF")
  
  resume=save_resume_analysis(
    db=db,
    filename=file.filename or "unknown.pdf",
    resume_text=text,
    job_description=job_description
  )
  
  return {
    "id": resume.id,
    "filename": resume.filename,
    "extracted_skills": resume.extracted_skills,
    "required_skills": resume.required_skills,
    "matched_skills": resume.matched_skills,
    "missing_skills": resume.missing_skills,
    "match_percentage": resume.match_percentage
}
    
    


