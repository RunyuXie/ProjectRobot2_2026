"""
Step 1 - Capture training images for face recognition.

Run once for EACH person who will be recognised. The program shows the webcam
feed: align your face in the green box and press SPACE to save a grayscale
face crop. Aim for ~20 images per person with slightly different angles and
lighting. Press ESC or 'q' to finish.

Saved under dataset/<name>/name_N.jpg
"""
import os
import cv2

SIZE = (200, 200)
DATASET = "dataset"


def main():
    name = input("Enter the person's name (letters only, e.g. Alice): ").strip()
    if not name:
        print("No name given, exiting.")
        return

    out_dir = os.path.join(DATASET, name)
    os.makedirs(out_dir, exist_ok=True)

    cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    cap = cv2.VideoCapture(0)
    count = 0

    print("Press SPACE to save a face, ESC or 'q' to quit.")

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.imshow("Capture faces - SPACE to save", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == 27 or key == ord("q"):
            break
        if key == 32 and len(faces) == 1:  # SPACE, exactly one face in view
            x, y, w, h = faces[0]
            face = cv2.resize(gray[y:y + h, x:x + w], SIZE)
            count += 1
            path = os.path.join(out_dir, f"{name}_{count}.jpg")
            cv2.imwrite(path, face)
            print(f"Saved {path}")

    cap.release()
    cv2.destroyAllWindows()
    print(f"Captured {count} images for '{name}'.")


if __name__ == "__main__":
    main()
