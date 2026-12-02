import cv2,numpy as np
cam= cv2.VideoCapture(0)

#type 1 ke liye distance barabr aayegi for 2 points
#type 2 ke liye 2 points me distance minimum
#type 3 me 2 points jo axis par hn unki distance same ayegi



def arrowtype(shape):
    epsilon= 0.02*cv2.arcLength(shape,True)
    approx= cv2.approxPolyDP(shape,epsilon, True)
    print(len(approx))
    for pt in approx:
        cv2.circle(frame, (pt[0][0],pt[0][1]), 5, (0,255,0),2)
    for i in range(len(approx)-2):
        x1=approx[i][0][0]
        y1=approx[i][0][1]
        x2=approx[i+1][0][0]
        y2=approx[i+1][0][1]
        x3=approx[i+2][0][0]
        y3=approx[i+2][0][1]
        m1= np.arctan(abs((y1-y2)/(x1-x2)))
        m2= np.arctan(abs((y3-y2)/(x3-x2)))
        tip= abs(m1-m2)*180/3.14
        if tip<=90 and tip>=75:
            cv2.line(frame,(x1,y1),(x2,y2),(255,0,0),2)
            cv2.line(frame,(x3,y3),(x2,y2),(255,0,0),2)
    x=approx.ravel()[0]
    y=approx.ravel()[1]-10
    return [tip,(x,y)]

while cv2.waitKey(200) & 0xFF != ord("q"):
    _,frame=cam.read()
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    red1 = cv2.inRange(hsv, np.array([0, 120, 70]), np.array([10, 255, 255]))
    red2 = cv2.inRange(hsv, np.array([170, 120, 70]), np.array([180, 255, 255]))
    red = red1 | red2
    contours,_= cv2.findContours(red,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    if(len(contours)==0):
        continue
    cnt = max(contours, key=cv2.contourArea)
    # Returns: ((center_x, center_y), (width, height), angle_of_rotation)
    rect = cv2.minAreaRect(cnt)
    # 5. Convert the rectangle parameters into 4 corner coordinates
    box = cv2.boxPoints(rect)
    # Convert coordinates to integers so OpenCV can draw them
    box = np.intp(box)
    # angle= rect[2]
    # Returns ((center_x, center_y), (minor_axis, major_axis), angle)
    for cnt in contours:
        if len(cnt)>=5 and cv2.contourArea(cnt)>400:
            arrowtype(cnt)
            

    cv2.drawContours(frame, [box], 0, (0, 255, 0), 2)
    cv2.imshow("video",frame)
cv2.destroyAllWindows()
cam.release()