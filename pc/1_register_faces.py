"""
Step 1 - Register reference faces (one photo per person).

Put one clear, front-facing photo per person into the `references` folder,
then edit the REFERENCE_FACES list below with each person's name and photo
path. The script detects each face, computes a 128-d SFace embedding, and
saves the embeddings to references/features.npy and the names to
references/names.txt.

Only the compact embedding vector (not the raw image) is kept.
"""
import os
import numpy as np
import cv2

DETECTOR_MODEL = "face_detection_yunet_2023mar.onnx"
RECOGNIZER_MODEL = "face_recognition_sface_2021dec.onnx"
REF_DIR = "references"

# Edit this list: one entry per person -> (name, path to their photo).
REFERENCE_FACES = [
    ("Alice", "references/person1.jpg"),
    ("Bob", "references/person2.jpg"),
]


def main():
    detector = cv2.FaceDetectorYN.create(DETECTOR_MODEL, "", (320, 320), 0.9, 0.3, 5000)
    recognizer = cv2.FaceRecognizerSF.create(RECOGNIZER_MODEL, "")

    os.makedirs(REF_DIR, exist_ok=True)
    names = []
    features = []

    for name, path in REFERENCE_FACES:
        if not os.path.exists(path):
            print(f"ERROR: photo not found: {path}")
            continue
        img = cv2.imread(path)
        if img is None:
            print(f"ERROR: cannot read image: {path}")
            continue

        h, w = img.shape[:2]
        detector.setInputSize((w, h))
        _, faces = detector.detect(img)
        if faces is None or len(faces) == 0:
            print(f"ERROR: no face detected in {path}")
            continue

        # Use the largest detected face.
        face = max(faces, key=lambda f: f[2] * f[3])
        aligned = recognizer.alignCrop(img, face[:4])
        feature = recognizer.feature(aligned)  # shape (1, 128)

        names.append(name)
        features.append(feature.flatten())
        print(f"Registered '{name}' from {path}")

    if not features:
        print("No faces registered. Check the photo paths and that each photo "
              "shows a clear, front-facing face.")
        return

    np.save(os.path.join(REF_DIR, "features.npy"), np.array(features))
    with open(os.path.join(REF_DIR, "names.txt"), "w") as f:
        for n in names:
            f.write(n + "\n")
    print(f"Saved {len(features)} reference face(s) to {REF_DIR}/")


if __name__ == "__main__":
    main()
