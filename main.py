import cv2 as cv
from pupil_apriltags import Detector



detector = Detector(families='tag36h11')


cap=cv.VideoCapture(0);

while True:
    
    ret,frame=cap.read()
    frame=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
    results=detector.detect(frame)
    for r in results:
        (topLeft,topRight,bottomRight,bottomLeft)=r.corners
        topLeft=tuple(map(int, topLeft))
        topRight=tuple(map(int, topRight))
        bottomLeft=tuple(map(int, bottomLeft))
        bottomRight=tuple(map(int, bottomRight))
        cv.line(frame, topLeft, topRight, (0, 255, 0), 2)
        cv.line(frame, topRight, bottomRight, (0, 255, 0), 2)
        cv.line(frame, bottomLeft, bottomRight, (0, 255, 0), 2)
        cv.line(frame, topLeft, bottomLeft, (0, 255, 0), 2)

        
        (cX, cY) = map(int, r.center)
        cv.circle(frame, (cX, cY), 5, (0, 0, 255), -1)
    print(results)
    cv.imshow('window',frame)
    if cv.waitKey(1) & 0xFF ==ord('q'):
        break
cap.release()
cv.destroyAllWindows()

