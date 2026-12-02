import cv2, numpy as np
img=cv2.imread(r"C:\Users\FB3125AX\Downloads\problem.jpg")
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
gray= cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

#RECOGNIZING START AND END POINT
green = cv2.inRange(hsv, np.array([35, 80, 50]), np.array([85, 255, 255]))
gstart, _= cv2.findContours(green, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
maxgstart= max(gstart, key= cv2.contourArea)

red1 = cv2.inRange(hsv, np.array([0, 80, 70]), np.array([12, 255, 255]))
red2 = cv2.inRange(hsv, np.array([170, 80, 70]), np.array([179, 255, 255]))
red = red1 | red2 
rend, _= cv2.findContours(red, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
maxrend= max(rend, key= cv2.contourArea)

(x,y), rs= cv2.minEnclosingCircle(maxgstart)
start= (int(x),int(y))
rs=int(rs)+2
(x,y), re= cv2.minEnclosingCircle(maxrend)
end= (int(x),int(y))
re=int(re)+2


#PATH WORKING
_, thres= cv2.threshold(gray, 200,255, cv2.THRESH_BINARY)
cv2.circle(thres,start,rs,255,-1)
cv2.circle(thres,end,re,255,-1)

contours, _= cv2.findContours(thres, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
print(type(contours))
largest_contour = max(contours, key=cv2.contourArea)
M = cv2.moments(largest_contour)
for contour in contours:
    if cv2.contourArea(contour)==M["m00"]:
        continue
    epsilon=0.01*cv2.arcLength(contour, True)
    corners= cv2.approxPolyDP(contour,epsilon,True)
    cv2.drawContours(img, [contour], -1,(255,0,255), 2)
    
    
# def point_check(pt1,pt2,pt3):
#     x1,y1=pt1
#     if x2-x1!==0:
#         y= ((y2-y1)/(x2-x1))*(x3-x1) +y1
#         if y==y3:
#             return True
#         else:
#             return False
#     else:
#         if x1==x3:
#             return True
#         else:
#             return False






cv2.line(img,start,end,(255,0,0),2)

cv2.imshow("threshold",thres)
cv2.imshow("obstacle",img)
cv2.waitKey(0)
cv2.destroyAllWindows()