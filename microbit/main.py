"""
Task 3 - Show the number sent by the PC after face recognition.

The PC runs the face recognizer and writes a single digit ("1", "2", "3", ...)
to the micro:bit over the USB serial connection. This program reads that
number and shows it on the LED matrix.

Flash this file to the micro:bit, then run pc/3_recognize_faces.py on the PC.
"""
from microbit import *

# Idle state: a single dot in the centre of the matrix.
display.show(Image("00000:00000:00900:00000:00000"))

while True:
    try:
        line = input().strip()
    except Exception:
        # USB connection reset while the PC opens the port; keep waiting.
        sleep(100)
        continue

    if line.isdigit():
        display.show(line)
    elif line:
        display.scroll(line, wait=False)
