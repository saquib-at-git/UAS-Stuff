import cv2,numpy as np
cam= cv2.VideoCapture(0)

while cv2.waitKey(200) &0xFF != ord("q"):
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
        if len(cnt)>=5 and cv2.contourArea(cnt)>500:
            ellipse = cv2.fitEllipse(cnt)
            angle= ellipse[2]
            # Draw the ellipse in green
            # cv2.ellipse(frame, ellipse, (0, 255, 0), 2)
            print(angle)
    cv2.drawContours(frame, [box], 0, (0, 255, 0), 2)
    cv2.imshow("video",frame)
cv2.destroyAllWindows()
cam.release()
