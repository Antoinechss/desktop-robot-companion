# Tests the Pi --> serial --> Pico --> pan servo chain without the camera.
# Run on the Pi from ~/pi/tests with the Pico's main.py running.
import sys, time
sys.path.insert(0, "..")
from pico_link import open_link, send

ser = open_link()

# Sweep the head left <-> right 3 times
try:
    for _ in range(3):
        for i in range(-10, 11):
            send(ser, f"look {i * 0.1:.2f}")
            time.sleep(0.1)
        for i in range(10, -11, -1):
            send(ser, f"look {i * 0.1:.2f}")
            time.sleep(0.1)
    send(ser, "look 0")
finally:
    ser.close()
