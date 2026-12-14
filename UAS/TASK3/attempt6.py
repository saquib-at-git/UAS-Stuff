import cv2, math, numpy as np
cam= cv2.VideoCapture(0)

def arrowtype(shape):
    solidity= cv2.contourArea(shape) / cv2.contourArea(cv2.convexHull(shape))
    if solidity > 0.8:
        return 3
    elif solidity > 0.6:
        return 1
    else:
        return 2

def calculate_angle(shape,centre):
    epsilon = 0.02 * cv2.arcLength(shape, True)
    approx = cv2.approxPolyDP(shape, epsilon, True)
    corners = np.append(approx, np.array([approx[0],approx[1]]), axis=0)
    dis= 100000
    tip=[0,0]
    for i in range(len(approx)):
        p1 = corners[i][0]
        p2 = corners[i+1][0]
        p3 = corners[i+2][0]
        dis1=math.dist(p1,p2)
        dis2=math.dist(p2,p3)
        if dis1<=dis2+10 and dis1>dis2-10:
            if dis>dis2:
                dis=dis2
                tip=p2
    y=centre[1]-tip[1]
    x=centre[0]-tip[0]
    angle= math.atan2(y,x)
    angle= angle * 180 / 3.14
    if arrow==3:
        if angle<180:
            angle=180+angle
        else:
            angle=angle-180 
    else:
        angle=180-angle
    cv2.circle(frame, (tip[0], tip[1]), 5, (0, 255, 0), 2)
    return int(angle)
        

while cv2.waitKey(100) & 0xFF != ord("q"):
    _,frame=cam.read()
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    red1 = cv2.inRange(hsv, np.array([0, 120, 70]), np.array([10, 255, 255]))
    red2 = cv2.inRange(hsv, np.array([170, 120, 70]), np.array([180, 255, 255]))
    red = red1 | red2
    contours,_= cv2.findContours(red,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    if(len(contours)==0):
        continue

    for cnt in contours:
        if cv2.contourArea(cnt)>500:
            rect = cv2.minAreaRect(cnt) # Returns: ((center_x, center_y), (width, height), angle_of_rotation)
            box = cv2.boxPoints(rect)
            box = np.intp(box)
            arrow= arrowtype(cnt)
            angle= calculate_angle(cnt,rect[0])
            cv2.putText(frame, f"Arrow Type {arrow}", box[0], cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(frame, f"Angle=  {angle}", box[2], cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.drawContours(frame, [box], 0, (0, 255, 0), 2)
    cv2.imshow("video",frame)
