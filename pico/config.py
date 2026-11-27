# --- Pins
SPI_SCK = 18
SPI_MOSI = 19
SPI_BAUD = 31_250_000
TFT_CS = 17
TFT_DC = 16
TFT_RST = 20
TFT_SIZE = 240
PAN_PIN = 14

# --- Servo
SERVO_FREQ = 50
EASE = 0.15 # fraction of remaining distance to target covered every 10ms 
# Pan (bigger angle = left). If you change these, update PAN_LEFT_DEG / PAN_RIGHT_DEG in pi/config.py
PAN_CENTER = 115
PAN_MIN = 50   # right limit
PAN_MAX = 155  # left limit

# --- Timings 
BLINK_DURATION = 150
BLINK_MIN = 2000
BLINK_MAX = 6000
GAZE_MIN = 1500
GAZE_MAX = 4000
IDLE_AFTER = 3000
SLEEP_AFTER = 30000

# --- Gaze 
GAZE_RANGE = 25