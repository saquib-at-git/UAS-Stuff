import cv2, numpy as np

cam = cv2.VideoCapture(0)

def shapetype(shape):
    epsilon= 0.05*cv2.arcLength(shape,True)
    approx= cv2.approxPolyDP(shape,epsilon, True)
    corners= len(approx)
    match corners:
        case 3:
            id="triangle"
        case 4:
            id="square"
        case 5:
            id="pentagon"
        case 6:
            id="hexagon"
        case _:
            id=""
    x=approx.ravel()[0]
    y=approx.ravel()[1]-10
    return [id,(x,y)]

while cv2.waitKey(1) & 0xFF != ord("q"):
    _, frame = cam.read()
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    red1 = cv2.inRange(hsv, np.array([0, 120, 70]), np.array([10, 255, 255]))
    red2 = cv2.inRange(hsv, np.array([170, 120, 70]), np.array([180, 255, 255]))
    red = red1 | red2
    blue = cv2.inRange(hsv, np.array([95, 100, 70]), np.array([135, 255, 255]))

    blueshape,_=cv2.findContours(blue,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    if len(blueshape)==0:
        continue
    bshape=max(blueshape, key=cv2.contourArea)
    redshape,_=cv2.findContours(red,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    if len(redshape)==0:
        continue
    rshape=max(redshape,key=cv2.contourArea)

    big=max(bshape,rshape,key=cv2.contourArea)
    small=min(bshape,rshape,key=cv2.contourArea)
    andar= shapetype(small)[0]
    bahar,coords= shapetype(big)
    
    ans=andar+" in a "+bahar
    cv2.putText(frame,ans,coords,cv2.FONT_HERSHEY_COMPLEX,1,(255,0,255),2)
    cv2.drawContours(frame,[rshape],-1,(0,0,255),3)
    cv2.drawContours(frame,[bshape],-1,(0,0,255),3)
    cv2.imshow("img",frame)

cv2.destroyAllWindows()
cam.release()