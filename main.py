import cv2
import os

harFile = r"C:\Users\m\Desktop\open cv\lesson8\haarcascade_frontalface_default.xml"
dataSet = r"C:\Users\m\Desktop\open cv\lesson8\datasets"

#how to create folder
subData = "miriam"
path = os.path.join(dataSet, subData)
if not os.path.isdir(path):
    os.mkdir(path)

(width, height) = (130, 100)

face_cascade = cv2.CascadeClassifier(harFile)

webcam = cv2.VideoCapture(0)
count = 1

while count <= 30:
    #ret = return t/f if the cameras on and if the image is being captured, im = frames/images
    (ret, im) = webcam.read()
    grey = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    #(image,scalefactor, min neighbours)
    faces = face_cascade.detectMultiScale(grey, 1.3, 4)
    print(faces)

    for (x,y,w,h) in faces:
        cv2.rectangle(im, (x,y), (x + w, y + h), (255, 0, 0), 2)
        face = grey[y:y + h, x:x + w]
        faceResize = cv2.resize(face, (width, height))
        cv2.imwrite('% s/% s.png' % (path, count), faceResize)
    count +=1

    cv2.imshow('OpenCV', im)
    key = cv2.waitKey(0)
    if key == 27:
        break
    