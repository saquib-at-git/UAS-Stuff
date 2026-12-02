import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open camera (Running Headless/No Camera connected)")
else:
    print("Press 'q' inside the video window to exit.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        cv2.imshow('OpenCV Test', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
