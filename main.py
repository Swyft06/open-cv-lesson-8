import cv2
import os

haarfile = r"C:\Users\Hiroki\Desktop\Open CV\Lesson 8\haarcascade_frontalface_default.xml"
datasets = r"C:\Users\Hiroki\Desktop\Open CV\Lesson 8\datasets"

subdata = "Hiroki"

path = os.path.join(datasets,subdata)

if not os.path.isdir(path):
    os.mkdir(path)

face_cascade = cv2.CascadeClassifier(haarfile)

webcam = cv2.VideoCapture(0)

(width,height) = (130,100)

count = 1

while count <= 30:
    (ret,img) = webcam.read()
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray,1.3,4)
    print(faces)

    for (x,y,w,h) in faces:
        cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)
        face = gray[y:y+h,x:x+w]
        face_resize = cv2.resize(face,(width,height))
        cv2.imwrite('% s/% s.png' % (path,count),face_resize)
    count += 1
    cv2.imshow("Output",img)
    key = cv2.waitKey(0)
    if key == 27:
        break



