import cv2
img= cv2.imread("UAS/TASK2/Pasted image (3).png")
gray= cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
contours, _= cv2.findContours(gray,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
for cnt in contours:
    cv2.drawContours(img,cnt,-1,(0,255,0),2)
print(cv2.contourArea(contours))


cv2.imshow("abc",img)
cv2.waitKey()
cv2.destroyAllWindows()
