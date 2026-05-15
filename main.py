import cv2 as cv
from pupil_apriltags import Detector



detector = Detector(families='tag36h11')


cap=cv.VideoCapture(1, cv.CAP_DSHOW)

left_realX  = float(input("Enter x of first:")) 
right_realX = float(input("enter x of third:"))



while True:
    ret,frame=cap.read()
    frame=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
    results=detector.detect(frame)
    sorted_tags = []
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
    tag_count=len(results)
    if tag_count==3:
        sorted_tags=sorted(results, key=lambda r: r.center[0])
        left_tag  = sorted_tags[0]  
        right_tag = sorted_tags[2]

        left_pixelX   = left_tag.corners[0][0]
        right_pixelX  = right_tag.corners[0][0]
        center_pixelX = sorted_tags[1].center[0]
        
        ratioPos=(center_pixelX-left_pixelX)/(right_pixelX-left_pixelX)
        realX=left_realX+ratioPos*(right_realX-left_realX)
        print("ratio:",ratioPos," realXPos:",realX)

    else:
        print("not three tags")
   

    cv.imshow('window',frame)
    if cv.waitKey(1) & 0xFF ==ord('q'):
        break
cap.release()
cv.destroyAllWindows()

