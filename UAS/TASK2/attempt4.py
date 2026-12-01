import cv2,math

cam= cv2.VideoCapture(0)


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
    return [id,(int(x),int(y))]


while cv2.waitKey(1) & 0xFF != ord("q"):
    _,frame=cam.read()
    shapes=[]
    dict={}

    #frame= cv2.imread("UAS/TASK2/Pasted image (3).png")
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    edge=cv2.Canny(gray,100,200)
    cv2.imshow("ed",edge)

    contours, hier= cv2.findContours(edge,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours:
        if cv2.contourArea(cnt)>200:
            out= shapetype(cnt)
            shapes.append(out)
        else:
            shapes.append(None)
    some=hier[0]
    #print(shapes)

    for i in range(len(some)):
        child,par= int(some[i][2]),int(some[i][3])
        if child==-1 and shapes[i]!=None:
            cv2.drawContours(frame,contours[i],-1,(0,255,0),3)
            cv2.putText(frame,shapes[i][0],shapes[i][1],cv2.FONT_HERSHEY_COMPLEX,1.5,(0,0,255),1)
        else:
            try:
                dict[par].append(i)
            except KeyError:
                dict[par]=[i]
    for par in dict:
        if shapes[par]==None:
            continue
        txt= "in "+shapes[par][0]
        for child in dict[par]:
            if shapes[child]==None:
                continue
            try:
                if shapes[child][0]!="":
                    if not (math.dist(shapes[child][1],shapes[par][1])<=25):
                        txt=shapes[child][0]+", "+txt
            except AttributeError:
                a=1
        if txt[:2]!="in":
            cv2.drawContours(frame,contours[par],-1,(0,255,0),3)
            cv2.putText(frame,txt,shapes[par][1],cv2.FONT_HERSHEY_COMPLEX,1.5,(0,0,255),1)
    
    cv2.imshow("video",frame)


cv2.destroyAllWindows()
cam.release()