"""
Step 2 - Train the face recognizer on the captured dataset.

Reads every image under dataset/<person>/ and trains an LBPH face recognizer
(cv2.face.LBPHFaceRecognizer). Saves the model to trainer.yml and the
id -> name mapping to labels.txt.
"""
import os
import cv2
import numpy as np

DATASET = "dataset"
MODEL = "trainer.yml"
LABELS = "labels.txt"


def main():
    recognizer = cv2.face.LBPHFaceRecognizer_create()

    faces = []
    labels = []
    label_map = {}
    current_label = 0

    for person in sorted(os.listdir(DATASET)):
        person_dir = os.path.join(DATASET, person)
        if not os.path.isdir(person_dir):
            continue
        label_map[current_label] = person
        for fname in os.listdir(person_dir):
            img = cv2.imread(os.path.join(person_dir, fname), cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue
            faces.append(img)
            labels.append(current_label)
        current_label += 1

    if not faces:
        print("No training images found. Run 1_capture_faces.py first.")
        return

    recognizer.train(faces, np.array(labels))
    recognizer.write(MODEL)

    with open(LABELS, "w") as f:
        for label_id, name in label_map.items():
            f.write(f"{label_id},{name}\n")

    print(f"Trained on {len(faces)} images for {current_label} people.")
    print(f"Model saved to {MODEL}, labels saved to {LABELS}.")


if __name__ == "__main__":
    main()
