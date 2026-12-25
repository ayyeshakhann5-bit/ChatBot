import cv2
import numpy as np

from fastapi import APIRouter,UploadFile,File,HTTPException
from app.services.face_detection import validate_face

router=APIRouter(prefix="/images",tags=["image"])

@router.post("/validate")
async def validate_image(file:UploadFile=File(...)):
  if file.content_type not in ["image/jpeg","image/png"]:
    raise HTTPException(
      status_code=400,
      detail="Only JPEG and PNG images are allowed"
    )
    
  max_bytes=5*1024*1024
  contents=await file.read(max_bytes+1)

  
  if len(contents)>max_bytes:
    raise HTTPException(
      status_code=413,
      detail="Image must be 5 MiB or smaller"
    )
  
  if not contents:
    raise HTTPException(
      status_code=400,
      detail="Empty image file"
    )
    
  image_array=np.frombuffer(contents,np.uint8)  
  try:
    
   image=cv2.imdecode(image_array,cv2.IMREAD_COLOR)
  except cv2.error:
    image=None
      
  
  if image is None:
    raise HTTPException(
      status_code=400,
      detail="Invalid image file"
    )

    
  is_valid,message=validate_face(image)
  
  if not is_valid:
    raise HTTPException(
      status_code=422,
      detail=message
    )  
    
  return{
    "accepted":True,
    "message":message
  }   
    
  
  