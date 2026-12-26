from fastapi import APIRouter,UploadFile,File,HTTPException,Depends,Form
import tempfile
from pathlib import Path
from app.services.chat_service import process_chat
from starlette.concurrency import run_in_threadpool
from app.services.voice_service import transcribe_audio
from app.routes.chat import get_current_employee
import base64
from app.services.tts_service import generate_speech


router=APIRouter(prefix="/voice",tags=["Voice"])

ALLOWED_TYPES={
  "audio/wav",
  "audio/x-wav",
  "audio/mpeg",
  "audio/mp4",
  "audio/webm",
  "audio/x-m4a"
}

MAX_AUDIO_SIZE=10*1024*1024

@router.post("/chat")
async def voice_chat(file:UploadFile=File(...),conversation_id:str=Form(...),employee_id:int=Depends(get_current_employee)):
  if file.content_type not in ALLOWED_TYPES:
    raise HTTPException(
      status_code=400,
      detail="Please upload a supported audio file"
    )
    
  audio_bytes=await file.read(MAX_AUDIO_SIZE+1)
  if len(audio_bytes)>MAX_AUDIO_SIZE:
    raise HTTPException(
      status_code=413,
      detail="Audio file exceeds the 10 MiB limit"
    )
    
  if not audio_bytes:
    raise HTTPException(
      status_code=400,
      detail="Audio file is empty"
    )
    
  suffix=Path(file.filename or "").suffix.lower() 
  if suffix not in {".m4a",".mp3",".wav",".webm",".ogg"}:
    suffix=".m4a"
    
  with tempfile.NamedTemporaryFile(suffix=suffix,delete=False) as temp_audio:
     temp_path=Path(temp_audio.name)
      
  try:
    temp_path.write_bytes(audio_bytes)
    transcript=await run_in_threadpool(
      transcribe_audio,str(temp_path)
    )
    
    chat_result=await run_in_threadpool(process_chat,employee_id=employee_id,message=transcript,conversation_id=conversation_id)
    answer=chat_result["response"]
    speech_path=await run_in_threadpool(generate_speech,answer)
    
    try:
      audio_bytes=speech_path.read_bytes()
      audio_base64=base64.b64encode(audio_bytes).decode("ascii")
      
    finally:
      speech_path.unlink(missing_ok=True)  
    return {
      "transcript":transcript,
      "answer":answer,
      "audio_format":"aiff",
      "audio_base64":audio_base64
      }
  
  finally:
    temp_path.unlink(missing_ok=True)
        
      
    