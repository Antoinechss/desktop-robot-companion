# Tests the Pi --> serial --> Pico --> pan servo chain without the camera.
# Run on the Pi from ~/pi/tests with the Pico's main.py running.
import sys, time
sys.path.insert(0, "..")
from pico_link import open_link, send
from config import PAN_LEFT_DEG, PAN_RIGHT_DEG

ser = open_link()

# Sweep the head from its left limit to its right limit and back, 3 times
try:
    for _ in range(3):
        for deg in range(-PAN_LEFT_DEG, PAN_RIGHT_DEG + 1, 5):
            send(ser, f"look {deg}")
            time.sleep(0.1)
        for deg in range(PAN_RIGHT_DEG, -PAN_LEFT_DEG - 1, -5):
            send(ser, f"look {deg}")
            time.sleep(0.1)
    send(ser, "home")
finally:
    ser.close()
