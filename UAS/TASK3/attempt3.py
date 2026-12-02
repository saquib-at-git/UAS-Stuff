import cv2,numpy as np,math
cam= cv2.VideoCapture(0)


def arrowtype(shape,dabba):
    epsilon= 0.02*cv2.arcLength(shape,True)
    approx= cv2.approxPolyDP(shape,epsilon, True)
    for pt in approx:
        cv2.circle(frame, (pt[0][0],pt[0][1]), 5, (0,255,0),2)
    match len(approx):
        case 7:
            arrtype=1
            cv2.drawContours(frame, [dabba], 0, (0, 255, 0), 2)
            return [arrtype, type1(approx)]
        case 6:
            arrtype=2
            cv2.drawContours(frame, [dabba], 0, (0, 255, 0), 2)
            return [arrtype, type1(approx)]
        case 4:
            arrtype=3
            cv2.drawContours(frame, [dabba], 0, (0, 255, 0), 2)
            return [arrtype, type1(approx)]

def type1(corners):
    for i in range(len(corners)):
        p1=corners[i][0]
        dis=math.dist(p1,corners[i+1][0])
        for j in range(i+2,len(corners),1):
            d= math.dist(p1,corners[j][0])
            if d<=(dis+20) or d>=(dis-20):
                return p1


while cv2.waitKey(200) &0xFF != ord("q"):
    _,frame=cam.read()
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    red1 = cv2.inRange(hsv, np.array([0, 120, 70]), np.array([10, 255, 255]))
    red2 = cv2.inRange(hsv, np.array([170, 120, 70]), np.array([180, 255, 255]))
    red = red1 | red2
    contours,_= cv2.findContours(red,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    if(len(contours)==0):
        continue
    
    # Returns: ((center_x, center_y), (width, height), angle_of_rotation)
    
    # 5. Convert the rectangle parameters into 4 corner coordinates
    
    # Convert coordinates to integers so OpenCV can draw them
    
    # angle= rect[2]
    # Returns ((center_x, center_y), (minor_axis, major_axis), angle)
    for cnt in contours:
        rect = cv2.minAreaRect(cnt)
        box = cv2.boxPoints(rect)
        box = np.intp(box)
        if len(cnt)>=5 and cv2.contourArea(cnt)>500:
            o=arrowtype(cnt,box)
            if o== None:
                continue
            id= o[0]
            x2,y2= o[1]
            x1,y1= rect[0]
    cv2.imshow("video",frame)
cv2.destroyAllWindows()
cam.release()



