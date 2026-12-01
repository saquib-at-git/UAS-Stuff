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






