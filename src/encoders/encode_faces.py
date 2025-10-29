# src/encoders/encode_faces.py
import os, pickle, face_recognition, numpy as np

DATA_DIR = "data/students"
OUT = "models/face_encodings.pkl"
os.makedirs("models", exist_ok=True)

encodings = {}

for roll in sorted(os.listdir(DATA_DIR)):
    person_dir = os.path.join(DATA_DIR, roll)
    if not os.path.isdir(person_dir):
        continue

    img_path = os.path.join(person_dir, "face.jpg")
    if not os.path.exists(img_path):
        print(f"No face.jpg found for {roll}, skipping.")
        continue

    try:
        image = face_recognition.load_image_file(img_path)
        faces = face_recognition.face_encodings(image)
        if not faces:
            print(f"No face found in {img_path}. Try a clearer photo.")
            continue
        encodings[roll] = faces[0].tolist()
        print(f"Encoded {roll} successfully.")
    except Exception as e:
        print(f"Error with {roll}: {e}")

with open(OUT, "wb") as f:
    pickle.dump(encodings, f)

print(f"\n✅ Encoded {len(encodings)} students. Saved to {OUT}")