# ProjectRobot2 — Face Recognition with micro:bit (Agile / Scrum)

A vision-enabled micro:bit robot: a PC webcam recognises faces with OpenCV,
maps each known face to a number, sends that number to the micro:bit over USB
serial, and the micro:bit shows it on its LED matrix. The recognised face data
is protected with a SHA-256 hash.

## Architecture

```
+------------------+        USB serial ("1\n")         +--------------------+
|  PC (webcam)     |  ------------------------------>  |  micro:bit robot   |
|  OpenCV face     |                                   |  LED matrix shows  |
|  recognition     |  face -> number -> SHA-256 hash   |  the number        |
+------------------+                                   +--------------------+
```

## Hardware

- BBC micro:bit (V1/V2) + USB cable
- The robot car from ProjectRobot1 (chassis + motors). Optional here: this
  project only needs the LED matrix, but keep the car as the physical "robot".
- A PC webcam.

## PC setup (once)

```bash
pip install --upgrade pip
pip install -r pc/requirements.txt
```

Installs `opencv-contrib-python` (contains the `cv2.face` LBPH recogniser),
`numpy` and `pyserial`.

## micro:bit setup

Flash the files in `microbit/` with the Mu editor:

- `display_numbers.py` — standalone demo of Task 2 (buttons cycle 1/2/3).
- `main.py` — the real program: waits for a number over USB serial and shows
  it (used by Task 3).

## Run the tasks

### Task 2 — show numbers on the LED matrix

Flash `microbit/display_numbers.py`. Press A to cycle 1 -> 2 -> 3, B to smile.
No PC needed.

### Task 3 — recognise different faces -> different numbers

1. Capture training images (once per person):

   ```bash
   cd pc
   python 1_capture_faces.py
   ```

   Type the person's name, then press SPACE about 20 times per person with
   slightly different angles and lighting. Do this for at least two people.

2. Train the recogniser:

   ```bash
   python 2_train_recognizer.py
   ```

3. Flash `microbit/main.py`, connect the micro:bit by USB, then:

   ```bash
   python 3_recognize_faces.py
   ```

   A known face is labelled with its name and mapped number, the number is
   sent to the micro:bit LED, and the terminal prints a SHA-256 hash of the
   protected face data.

### Task 4 — protect the face data (hashing)

Done inside `3_recognize_faces.py`: `sha256(face_bytes + name)`. Raw biometric
data is never logged — only its hash.

## Troubleshooting

- micro:bit resets when the PC opens its serial port; the script waits 2 s
  after connecting and `main.py` ignores the reset.
- If faces are never recognised, **raise** `CONFIDENCE_THRESHOLD` in
  `3_recognize_faces.py` (accept weaker matches). If strangers keep matching,
  **lower** it.
- If no micro:bit is found, set `PORT = "COM3"` (find the port in Mu or
  Device Manager) instead of auto-detection.

## Mapping to the assignment

| Assignment task          | Where implemented |
|--------------------------|-------------------|
| Build the robot          | reuse ProjectRobot1 car; micro:bit = controller |
| Display numbers on LED   | `microbit/display_numbers.py`, `microbit/main.py` |
| Recognise faces          | `pc/1_capture_faces.py`, `pc/2_train_recognizer.py`, `pc/3_recognize_faces.py` |
| Protect face data        | SHA-256 in `pc/3_recognize_faces.py` |
