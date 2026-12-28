from fastapi import APIRouter,UploadFile,File,HTTPException,Form
from app.services.resume_service import extract_skills,extract_resume_from_bytes,match_skills
from pypdf.errors import PdfReadError



router=APIRouter(prefix="/resumes",tags=["Resume Analyzer"])

@router.post("/analyze")
async def analyze_resume(file:UploadFile=File(...),job_description:str=Form(...)):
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
  
  return{
    "filename":file.filename,
    "skills":extract_skills(text),
    **match_skills(text,job_description)
  }
    
    


