import face_recognition
import os
import pickle

known_encodings = []
known_names = []

dataset_path = "dataset"

for person_name in os.listdir(dataset_path):
    person_folder = os.path.join(dataset_path, person_name)

    if not os.path.isdir(person_folder):
        continue

    for image_name in os.listdir(person_folder):
        image_path = os.path.join(person_folder, image_name)

        try:
            image = face_recognition.load_image_file(image_path)
            encodings = face_recognition.face_encodings(image)

            if len(encodings) > 0:
                known_encodings.append(encodings[0])
                known_names.append(person_name)
                print(f"Trained: {person_name} -> {image_name}")

        except Exception as e:
            print(f"Error in {image_path}: {e}")

model = {
    "encodings": known_encodings,
    "names": known_names
}

os.makedirs("models", exist_ok=True)

with open("models/face_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved successfully!")