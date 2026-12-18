"""
Step 2 - Live face recognition -> LED number + protected (hashed) face data.

Loads the reference faces registered by 1_register_faces.py, then recognises
faces in the live webcam stream using SFace (128-d embeddings). Each known face
is mapped to a number (person 1 -> "1", person 2 -> "2", ...; unknown -> "0").

Protects face data: computes a SHA-256 hash of the 128-d embedding so raw
biometric data is never logged in plaintext.

Sends the number to the micro:bit over USB serial for display on the LED matrix.
Run with the micro:bit connected via USB and running microbit/main.py.
"""
import hashlib
import time
import os
import numpy as np
import cv2
import serial
import serial.tools.list_ports

DETECTOR_MODEL = "face_detection_yunet_2023mar.onnx"
RECOGNIZER_MODEL = "face_recognition_sface_2021dec.onnx"
REF_DIR = "references"

# Cosine similarity threshold for a match (OpenCV's recommended default is 0.363).
# Raise it to accept weaker matches, lower it to reject strangers.
THRESHOLD = 0.363

# Set to a specific COM port (e.g. "COM3") to skip auto-detection, or None.
PORT = None


def load_references():
    names = []
    with open(os.path.join(REF_DIR, "names.txt")) as f:
        names = [line.strip() for line in f if line.strip()]
    features = np.load(os.path.join(REF_DIR, "features.npy"))
    return names, features


def find_microbit():
    for port in serial.tools.list_ports.comports():
        desc = (port.description or "").lower()
        if "micro:bit" in desc or "microbit" in desc or "mbed" in desc:
            return port.device
    return None


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main():
    if not os.path.exists(os.path.join(REF_DIR, "features.npy")):
        print("No registered faces found. Run 1_register_faces.py first.")
        return

    names, ref_features = load_references()
    print(f"Loaded {len(names)} reference face(s): {', '.join(names)}")

    detector = cv2.FaceDetectorYN.create(DETECTOR_MODEL, "", (320, 320), 0.9, 0.3, 5000)
    recognizer = cv2.FaceRecognizerSF.create(RECOGNIZER_MODEL, "")

    # Open the micro:bit serial link (the same USB cable that powers it).
    port = PORT or find_microbit()
    ser = None
    if port:
        try:
            ser = serial.Serial(port, 115200, timeout=1)
            ser.dtr = False
            ser.rts = False
            print(f"Connected to micro:bit on {port}.")
            time.sleep(2)  # let the micro:bit settle after the USB reset
        except Exception as exc:
            print(f"Could not open {port}: {exc}")
    else:
        print("WARNING: micro:bit not found - LED display disabled.")
        print("Available ports:", [p.device for p in serial.tools.list_ports.comports()])

    cap = cv2.VideoCapture(0)
    last_number = None
    last_send = 0.0

    print("Recognition running. Press ESC to quit.")
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        h, w = frame.shape[:2]
        detector.setInputSize((w, h))
        _, faces = detector.detect(frame)

        if faces is not None:
            for face in faces:
                aligned = recognizer.alignCrop(frame, face[:4])
                feature = recognizer.feature(aligned)

                best_name, best_score = "unknown", 0.0
                for name, ref in zip(names, ref_features):
                    score = float(recognizer.match(
                        feature, ref.reshape(1, -1), cv2.FaceRecognizerSF_FR_COSINE))
                    if score > best_score:
                        best_score, best_name = score, name

                if best_score >= THRESHOLD:
                    name, number = best_name, str(names.index(best_name) + 1)
                else:
                    name, number = "unknown", "0"

                # Protect the face data: hash embedding bytes + identity.
                digest = sha256_hex(feature.tobytes() + name.encode("utf-8"))

                x, y, fw, fh = face[:4].astype(int)
                cv2.rectangle(frame, (x, y), (x + fw, y + fh), (0, 255, 0), 2)
                label = f"{name} -> LED {number} ({best_score:.2f})"
                cv2.putText(frame, label, (x, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

                # Send the number to the micro:bit (once per second, on change).
                now = time.time()
                if ser and number != last_number and now - last_send > 1.0:
                    ser.write((number + "\n").encode("utf-8"))
                    last_number, last_send = number, now
                    print(f"[{time.strftime('%H:%M:%S')}] {name} -> number {number}")
                    print(f"    SHA-256 (protected face data): {digest[:32]}...")

        cv2.imshow("Face Recognition", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    if ser:
        ser.close()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
