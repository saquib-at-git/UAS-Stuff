import cv2

#cam= cv2.VideoCapture(0)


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

while cv2.waitKey(200) & 0xFF != ord("q"):
    #_,frame=cam.read()
    frame= cv2.imread("UAS/TASK2/Pasted image (2).png",1)
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    edge=cv2.Canny(gray,100,200)
    contours, hier= cv2.findContours(edge,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    print(contours)
    for i in range(len(contours)):
        cnt=contours[i]
        if cv2.contourArea(cnt)>200:
            id1, pos= shapetype(cnt)
            if id1!="":
                print(hier[0][i])
                cv2.putText(frame,id1,pos,cv2.FONT_HERSHEY_COMPLEX,1,(255,0,255),1)
                cv2.drawContours(frame,[cnt],-1,(255,255,0),2)
    print(hier[0][i])
                
    cv2.imshow("video",frame)
    break
if cv2.waitKey() & 0xFF != ord("q"):
    cv2.destroyAllWindows()
#cam.release()