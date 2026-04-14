import cv2
import face_recognition
import pickle
import pandas as pd
import os
from datetime import datetime

# Check if trained model exists
if not os.path.exists("models/face_model.pkl"):
    print("Model not found. First choose option 2 to train the model.")
    exit()

# Load trained model
with open("models/face_model.pkl", "rb") as f:
    model = pickle.load(f)

known_encodings = model["encodings"]
known_names = model["names"]

# Create attendance folder/file
os.makedirs("attendance", exist_ok=True)
attendance_file = "attendance/attendance.csv"

if not os.path.exists(attendance_file):
    df = pd.DataFrame(columns=["Name", "Date", "Time"])
    df.to_csv(attendance_file, index=False)

# Open camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("Could not open camera")
    exit()

marked_today = set()

while True:
    ret, frame = cap.read()

    if not ret:
        print("Could not read camera frame")
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb)
    face_encodings = face_recognition.face_encodings(rgb, face_locations)

    for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):

        matches = face_recognition.compare_faces(known_encodings, face_encoding)
        name = "Unknown"

        if True in matches:
            index = matches.index(True)
            full_name = known_names[index]

            # If stored as ID_Name, show only name
            if "_" in full_name:
                student_id, student_name = full_name.split("_", 1)
                name = student_name
            else:
                name = full_name

            

            today = datetime.now().strftime("%d-%m-%Y")

            if (name, today) not in marked_today:
                df = pd.read_csv(attendance_file)

                already_exists = (
                    (df["Name"] == name) &
                    (df["Date"] == today)
                ).any()

                if already_exists:
                    print(f"{name} already marked today")

                if not already_exists:
                    now = datetime.now()

                    new_row = {
                        "Name": name,
                        "Date": today,
                        "Time": now.strftime("%H:%M:%S")
                    }

                    df.loc[len(df)] = new_row
                    df.to_csv(attendance_file, index=False)

                    print(f"{name} is present")
                    print(f"Attendance marked for {name}")

                marked_today.add((name, today))

        else:
            print("Face not recognized")

        # Draw rectangle and name
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(
            frame,
            name,
            (left, top - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    # Show present count
    cv2.putText(
        frame,
        f"Present: {len(marked_today)}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 0),
        2
    )

    cv2.imshow("Attendance System", frame)

    # Press q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()