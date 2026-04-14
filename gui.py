import tkinter as tk
import os


def capture():
    os.system("python src/capture_faces.py")


def train():
    os.system("python src/train_model.py")


def attendance():
    os.system("python src/recognize_faces.py")


root = tk.Tk()
root.title("Face Recognition Attendance System")
root.geometry("400x300")


tk.Label(root, text="Attendance System", font=("Arial", 18)).pack(pady=20)

tk.Button(root, text="Capture Faces", width=25, command=capture).pack(pady=10)
tk.Button(root, text="Train Model", width=25, command=train).pack(pady=10)
tk.Button(root, text="Start Attendance", width=25, command=attendance).pack(pady=10)

root.mainloop()