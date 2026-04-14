import cv2
import os

def create_folder(path):
    if not os.path.exists(path):
        os.makedirs(path)

student_id = input("Enter Student ID: ").strip()
student_name = input("Enter Student Name: ").strip()

folder_name = f"{student_id}_{student_name}"
save_path = f"dataset/{folder_name}"

create_folder(save_path)

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

print("Press 's' to save image and 'q' to quit")

count = 0

while True:
    ret, frame = cap.read()

    if not ret:
        print("Camera not working")
        break

    cv2.imshow("Capture Faces", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        image_path = os.path.join(save_path, f"{count}.jpg")
        cv2.imwrite(image_path, frame)
        print("Saved:", image_path)
        count += 1

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()