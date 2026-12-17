"""
Task 2 - Display numbers on the micro:bit LED matrix (standalone demo).

Flash this file to the micro:bit (e.g. with the Mu editor) and:
  - press button A to cycle through 1 -> 2 -> 3
  - press button B to show a smile briefly

No computer or camera is needed for this step.
"""
from microbit import *

numbers = ["1", "2", "3"]
index = 0

# Scroll once on startup so you can confirm the new program has been flashed.
display.scroll("123")
display.show(numbers[index])

while True:
    if button_a.is_pressed():
        index = (index + 1) % len(numbers)
        display.show(numbers[index])
        sleep(250)  # debounce so one press counts once
    if button_b.is_pressed():
        display.show(Image.HAPPY)
        sleep(500)
        display.show(numbers[index])
        sleep(250)
