from camera import setup_camera
from pico_link import open_link, send
from detection import parse_poses
import time
from config import (
    LOST_TIMEOUT,
    MIN_INTERVAL,
    HEARTBEAT,
    DEAD_ZONE,
    POSE_MODEL,
    K,
    HALF_FOV,
    PAN_LEFT_DEG,
    PAN_RIGHT_DEG,
)

# Serial protocol (Pi -> Pico):
#   look <deg>  head offset from centre in degrees (positive = right), means "a face is here"
#   home        recentre the head without changing the face mode

# --- Setup
imx500, picam2, intrinsics, frame_w, frame_h = setup_camera(POSE_MODEL, "pose estimation")
ser = open_link()


# --- State variables
last_sent_time = time.monotonic()
last_seen_time = time.monotonic()
centered = False
head_deg = 0.0  # where we asked the head to point, degrees from centre

try:
    while True:
        now = time.monotonic()
        faces = parse_poses(picam2.capture_metadata(), imx500)
        # Case A: >=1 target detected
        if faces:
            target = max(faces, key=lambda f: f.score)  # pick biggest score face
            centered = False
            last_seen_time = now

            x, _ = target.center
            since_sent = now - last_sent_time
            if since_sent > MIN_INTERVAL and abs(x) > DEAD_ZONE:
                # A face at the image edge (x = +-1) is HALF_FOV degrees off: correct a fraction K of it
                head_deg += K * x * HALF_FOV
                head_deg = max(-PAN_LEFT_DEG, min(PAN_RIGHT_DEG, head_deg))  # no windup past the limits
                send(ser, f"look {head_deg:.1f}")
                last_sent_time = now
            elif since_sent > HEARTBEAT:
                # Face centred: no correction, but tell the Pico someone is still there
                send(ser, f"look {head_deg:.1f}")
                last_sent_time = now

        # Case B: 0 target detected, back to centre after timeout
        else:
            if now - last_seen_time > LOST_TIMEOUT and not centered:
                send(ser, "home")
                centered = True
                head_deg = 0.0
                last_sent_time = now

finally:
    ser.close()
