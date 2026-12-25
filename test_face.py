import cv2
from app.services.face_detection import validate_face
from app.services.face_detection import face_cascade



image=cv2.imread("test_images/dog.jpg")

# is_valid,message=validate_face(image)

gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
faces=face_cascade.detectMultiScale(
  gray,
  scaleFactor=1.1,
  minNeighbors=5,
  minSize=(30,50)
  
)

print("Detected faces:",len(faces))

for x,y,w,h in faces:
  cv2.rectangle(image,(x,y),(x+w,y+h),(0,255,0),2)
  
cv2.imwrite("test_images/detection_result.jpg",image)  

# print("Accepted:",is_valid)
# print("Message:",message)