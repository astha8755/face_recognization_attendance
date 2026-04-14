import os

print("Face Recognition Attendance System")
print("1. Capture Faces")
print("2. Train Model")
print("3. Start Attendance")

choice = input("Enter choice: ")

if choice == "1":
    os.system("python src/capture_faces.py")

elif choice == "2":
    os.system("python src/train_model.py")

elif choice == "3":
    os.system("python src/recognize_faces.py")

else:
    print("Invalid choice")