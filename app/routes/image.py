import cv2
import numpy as np
import time
import logging

logger=logging.getLogger(__name__)
from fastapi import APIRouter,UploadFile,File,HTTPException
from app.services.face_detection import validate_face

router=APIRouter(prefix="/images",tags=["image"])

@router.post("/validate")
async def validate_image(file:UploadFile=File(...)):
  total_start=time.perf_counter()

  
  if file.content_type not in ["image/jpeg","image/png"]:
    raise HTTPException(
      status_code=400,
      detail="Only JPEG and PNG images are allowed"
    )
    
  max_bytes=100*1024*1024
  start_time=time.perf_counter()
  contents=await file.read(max_bytes+1)
  read_time=time.perf_counter()-start_time

  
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
  start_time=time.perf_counter()  
  image_array=np.frombuffer(contents,np.uint8)  
  try:
    
   image=cv2.imdecode(image_array,cv2.IMREAD_COLOR)
   decode_time=time.perf_counter()-start_time
  except cv2.error:
    image=None
      
  
  if image is None:
    raise HTTPException(
      status_code=400,
      detail="Invalid image file"
    )
  
  start_time=time.perf_counter()  
  height,width=image.shape[:2]
  max_dimension=2000
  if max(height,width)>max_dimension:
    scale=max_dimension/max(height,width)
    new_width=int(width*scale)
    new_height=int(height*scale)
    image=cv2.resize(
      image,
      (new_width,new_height),
      interpolation=cv2.INTER_AREA
    )
  resize_detection_time=time.perf_counter()-start_time
  
  start_time=time.perf_counter()  
  is_valid,message=validate_face(image)
  detection_time=time.perf_counter()-start_time
  
  
  total_time=time.perf_counter()-total_start
  
  logging.info(
    "Image Performance | "
    "read=%.4fs | decode=%.4fs | detection=%.4fs |  resize=%.4fs | total=%.4fs",
    read_time,
    decode_time,
    resize_detection_time,
    detection_time,
    total_time
    
  )
  
  if not is_valid:
    raise HTTPException(
      status_code=422,
      detail=message
    )  
    
  return{
    "accepted":True,
    "message":message
  }   
    
  
  