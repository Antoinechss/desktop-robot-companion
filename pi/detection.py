import numpy as np
from config import POSE_THRESHOLD, KP_THRESHOLD, POSE_SIZE_H_W
from picamera2.devices.imx500.postprocess_highernet import postprocess_higherhrnet

H, W = POSE_SIZE_H_W

class Face: 
    def __init__(
            self, center, score
    ): 
        self.center = center # (x, y) in [-1, 1]
        self.score = score


def parse_poses(metadata: dict, imx500): 
    poses = []
    
    # 1. Fetch raw outputs 
    np_outputs = imx500.get_outputs(metadata, add_batch=True)
    if np_outputs is None: 
        return []
    
    # 2. parser 
    keypoints, scores, boxes = postprocess_higherhrnet(
        outputs=np_outputs,
        img_size=POSE_SIZE_H_W,
        img_w_pad=(0, 0),
        img_h_pad=(0, 0),
        detection_threshold=POSE_THRESHOLD,
        network_postprocess=True,
    )
    if scores is None or len(scores) == 0:
        return []

    # 3. reshape 
    kp = np.reshape(np.stack(keypoints, axis=0), (len(scores), 17, 3)) # len(scores) = nb of people detected 
    for i in range(len(scores)): 
        nose_x, nose_y, nose_conf = kp[i][0]
        left_eye_x, left_eye_y, left_eye_conf = kp[i][1]
        right_eye_x, right_eye_y, right_eye_conf = kp[i][2]

        if nose_conf > KP_THRESHOLD: 
            face_point_x, face_point_y = nose_x, nose_y
        elif (right_eye_conf > KP_THRESHOLD and left_eye_conf > KP_THRESHOLD): 
            face_point_x, face_point_y = (left_eye_x + right_eye_x)/2, (left_eye_y + right_eye_y)/2
        else: 
            continue

        # Normalize 
        face_point_x_scaled, face_point_y_scaled = face_point_x / W * 2 - 1, face_point_y / H * 2 - 1

        poses.append(Face((face_point_x_scaled, face_point_y_scaled), scores[i]))

    return poses

