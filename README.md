# ProjectRobot2 — Face Recognition with micro:bit (Agile / Scrum)

A vision-enabled micro:bit robot: a PC webcam recognises faces with OpenCV
(SFace embeddings), maps each known face to a number, sends that number to the
micro:bit over USB serial, and the micro:bit shows it on its LED matrix. The
recognised face data is protected with a SHA-256 hash.

One reference photo per person is enough: SFace computes a 128-d embedding for
each face, and recognition compares live faces to these stored embeddings.

## Architecture

```
+------------------+        USB serial ("1\n")         +--------------------+
|  PC (webcam)     |  ------------------------------>  |  micro:bit robot   |
|  YuNet detect    |                                   |  LED matrix shows  |
|  SFace recognise |  face -> number -> SHA-256 hash   |  the number        |
+------------------+                                   +--------------------+
```

## Requirements

- Python 3 with: `opencv-contrib-python`, `numpy`, `pyserial`
  (see `pc/requirements.txt`)
- Two model files already in `pc/`:
  - `face_detection_yunet_2023mar.onnx` — face detection (YuNet)
  - `face_recognition_sface_2021dec.onnx` — face recognition (SFace)

## Setup the micro:bit

Flash `microbit/main.py` with the Mu editor. It waits for a number over USB
serial and shows it on the LED. (`microbit/display_numbers.py` is a standalone
button demo for Task 2.)

## Register your two faces (one photo per person)

1. Put one clear, front-facing photo per person into `pc/references/`, e.g.
   `person1.jpg` and `person2.jpg`.
2. Edit the `REFERENCE_FACES` list at the top of `pc/1_register_faces.py`:
   `("Alice", "references/person1.jpg")`, `("Bob", "references/person2.jpg")`.
3. Run:

   ```bash
   cd pc
   python 1_register_faces.py
   ```

   This saves `references/features.npy` and `references/names.txt`.

## Live recognition

1. Connect the micro:bit by USB (running `main.py`).
2. Run:

   ```bash
   python 2_recognize_faces.py
   ```

   A known face is labelled and mapped to a number, the number appears on the
   LED, and the terminal prints a SHA-256 hash of the protected face data.
   Press ESC to quit.

## Troubleshooting

- If no micro:bit is found, set `PORT = "COM3"` in `2_recognize_faces.py`.
- If faces are not recognised, **lower** `THRESHOLD` (default 0.363) to accept
  weaker matches; **raise** it to be stricter.
- If a photo reports "no face detected", use a clearer, front-facing photo.

## Mapping to the assignment

| Assignment task        | Where implemented |
|------------------------|-------------------|
| Display numbers on LED | `microbit/display_numbers.py`, `microbit/main.py` |
| Recognise faces        | `pc/1_register_faces.py`, `pc/2_recognize_faces.py` |
| Protect face data      | SHA-256 in `pc/2_recognize_faces.py` |
