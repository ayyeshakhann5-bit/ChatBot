import cv2

image=cv2.imread("test_images/image_test.jpg")

if image is None:
    raise FileNotFoundError("Could not read dog image")
  
height,width=image.shape[:2]

detector=cv2.FaceDetectorYN.create(
  "app/ml_models/face_detection_yunet_2023mar.onnx","",
  (width,height),
  score_threshold=0.9
)  

_,faces=detector.detect(image)

count=0 if faces is None else len(faces)

print("Detected faces:",count)

if faces is not None:
  for face in faces:
    print("Confidence:",round(float(face[-1]),3))