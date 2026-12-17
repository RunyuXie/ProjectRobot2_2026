"""
Step 3 - Live face recognition -> LED number + protected (hashed) face data.

- Detects faces with a Haar cascade.
- Recognises each face with the trained LBPH model -> maps the person to a
  number (person 1 -> "1", person 2 -> "2", ...; unknown -> "0").
- Protects the face data: computes a SHA-256 hash of the face image bytes and
  identity so raw biometric data is never logged in plaintext.
- Sends the number to the micro:bit over USB serial so it appears on the LED
  matrix.

Run after 2_train_recognizer.py, with the micro:bit connected via USB and
running microbit/main.py.
"""
import hashlib
import time
import os
import cv2
import serial
import serial.tools.list_ports

MODEL = "trainer.yml"
LABELS = "labels.txt"
CASCADE = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"

# Confidence is a distance returned by LBPH: lower = better match.
# Raise it to accept weaker matches, lower it to reject strangers.
CONFIDENCE_THRESHOLD = 100

# Set to a specific COM port (e.g. "COM3") to skip auto-detection, or None.
PORT = None


def load_labels():
    labels = {}
    if os.path.exists(LABELS):
        with open(LABELS) as f:
            for line in f:
                label_id, name = line.strip().split(",", 1)
                labels[int(label_id)] = name
    return labels


def find_microbit():
    for port in serial.tools.list_ports.comports():
        description = (port.description or "").lower()
        if "micro:bit" in description or "microbit" in description or "mbed" in description:
            return port.device
    return None


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main():
    if not os.path.exists(MODEL):
        print("Model not found. Run 2_train_recognizer.py first.")
        return

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(MODEL)
    labels = load_labels()
    cascade = cv2.CascadeClassifier(CASCADE)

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
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

        for (x, y, w, h) in faces:
            face = cv2.resize(gray[y:y + h, x:x + w], (200, 200))
            label_id, confidence = recognizer.predict(face)

            if confidence < CONFIDENCE_THRESHOLD:
                name = labels.get(label_id, "unknown")
                number = str(label_id + 1)
            else:
                name, number = "unknown", "0"

            # Protect the face data: hash image bytes + identity (SHA-256).
            digest = sha256_hex(face.tobytes() + name.encode("utf-8"))

            cv2.putText(frame, f"{name} -> LED {number}", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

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
