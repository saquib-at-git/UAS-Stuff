import cv2,math

cam= cv2.VideoCapture(0)

def calcangle(p1, center, p2):
  v1 = (p1[0] - center[0], p1[1] - center[1])
  v2 = (p2[0] - center[0], p2[1] - center[1])

  angle1 = math.atan2(v1[1], v1[0])
  angle2 = math.atan2(v2[1], v2[0])

  angle_deg = abs(math.degrees(angle1 - angle2))

  if angle_deg > 180:
    angle_deg = 360 - angle_deg

  return angle_deg

def seregation(angle):
    if angle<65 and angle>=55:
        return "triangle"
    elif angle<100 and angle>=80:
        return "square"
    elif angle<115 and angle>=98:
        return "pentagon"
    elif angle<=130 and angle>=115:
        return "hexagon"
    else:
        return ""

def shapetype(shape):
    epsilon= 0.05*cv2.arcLength(shape,True)
    approx= cv2.approxPolyDP(shape,epsilon, True)
    corners= len(approx)
    flag=0
    ang= calcangle(approx[corners-1][0],approx[0][0],approx[1][0])
    id= seregation(ang)
    ang= calcangle(approx[corners-2][0],approx[corners-1][0],approx[0][0])
    id1= seregation(ang)
    if id==id1:
        for i in range(corners-2):
            ang= calcangle(approx[i][0],approx[i+1][0],approx[i+2][0])
            id1= seregation(ang)
            if id!=id1:
                flag=1
                break
    else:
        flag=1
    if flag==1:
        id=""
    x=approx.ravel()[0]
    y=approx.ravel()[1]-10
    return [id, (int(x), int(y))]


while cv2.waitKey(10) & 0xFF != ord("q"):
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