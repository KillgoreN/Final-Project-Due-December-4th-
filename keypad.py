import time
import RPi.GPIO as GPIO

ROW = 21
COLS = [23, 12, 16, 20]
KEYS = ["3", "4", "1", "2"]

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(ROW, GPIO.OUT, initial=GPIO.LOW)
for pin in COLS:
    GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)


class KeyPressed(Exception):
    def __init__(self, key):
        self.key = key


def read_key():
    """Return the key currently pressed, or None."""
    GPIO.output(ROW, GPIO.HIGH)
    pressed = None
    for pin, key in zip(COLS, KEYS):
        if GPIO.input(pin) == GPIO.HIGH:
            pressed = key
    GPIO.output(ROW, GPIO.LOW)
    return pressed


def sleep(seconds):
    """Like time.sleep, but interrupts the animation if a key is pressed."""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        key = read_key()
        if key:
            raise KeyPressed(key)
        time.sleep(0.01)


def wait_for_key():
    while True:
        key = read_key()
        if key:
            return key
        time.sleep(0.01)


def wait_release():
    while read_key():
        time.sleep(0.01)
    time.sleep(0.05)  # debounce
