import cv2
from pathlib import Path

MODEL_PATH=(
  Path(__file__).resolve().parent.parent
  /"ml_models"
  /"face_detection_yunet_2023mar.onnx"
)

face_detector=cv2.FaceDetectorYN.create(
  str(MODEL_PATH),
  "",
  (320,320),
  score_threshold=0.9
)


def validate_face(image):
  height,width=image.shape[:2]
  face_detector.setInputSize((width,height))
  _,faces=face_detector.detect(image)

  
  face_count=0 if faces is None else len(faces)
  
  if face_count==0:
    return False,"No human face detected"
  
  if face_count>1:
    return False,"Multiple human face detected"
  
  return True,"Human Face Detected"


  