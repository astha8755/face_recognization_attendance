import cv2

for i in range(5):
    cap = cv2.VideoCapture(i)
    ret, frame = cap.read()

    if ret:
        print(f"Camera working on index {i}")
        cv2.imshow("Camera", frame)
        cv2.waitKey(0)
        cap.release()
        break

cv2.destroyAllWindows()