import time
from pathlib import Path

import cv2
import mediapipe as mp
import math
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.core.base_options import BaseOptions

MODEL_PATH = Path(__file__).parent / "pose_landmarker.task"

def count_angle(a, b, c):
    """Angle on point b, in (0, 180) degrees"""
    ba = math.atan2(a[1] - b[1], a[0] - b[0])
    bc = math.atan2(c[1] - b[1], c[0] - b[0])
    deg = abs(math.degrees(ba - bc))
    return 360 - deg if deg > 180 else deg

class PoseDetector:
    def __init__(self, num_poses=1):
        options = vision.PoseLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=str(MODEL_PATH)),
            running_mode=vision.RunningMode.VIDEO,
            num_poses=num_poses,
        )
        self.landmarker = vision.PoseLandmarker.create_from_options(options)

    def detect(self, img):
        """Wykrywa ciało na klatce BGR (takiej jak z OpenCV).

        Wynik ma m.in. `pose_landmarks`.
        """
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        return self.landmarker.detect_for_video(mp_image, int(time.monotonic() * 1000))

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.landmarker.close()


def draw_pose(img, result):
    """Rysuje punkty pose na `img`."""
    for hand in result.pose_landmarks:
        vision.drawing_utils.draw_landmarks(
            img,
            hand,
            vision.PoseLandmarksConnections.POSE_LANDMARKS,
            vision.drawing_styles.get_default_pose_landmarks_style(),
        )
