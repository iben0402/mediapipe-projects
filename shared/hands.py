import time
from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.core.base_options import BaseOptions

MODEL_PATH = Path(__file__).parent / "hand_landmarker.task"


class HandDetector:
    def __init__(self, num_hands=2):
        options = vision.HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=str(MODEL_PATH)),
            running_mode=vision.RunningMode.VIDEO,
            num_hands=num_hands,
        )
        self.landmarker = vision.HandLandmarker.create_from_options(options)

    def detect(self, img):
        """Wykrywa dłonie na klatce BGR (takiej jak z OpenCV).

        Wynik ma m.in. `hand_landmarks` (21 punktów na dłoń) i `handedness`.
        """
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        return self.landmarker.detect_for_video(mp_image, int(time.monotonic() * 1000))

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.landmarker.close()


def draw_hands(img, result):
    """Rysuje punkty i połączenia wszystkich wykrytych dłoni na `img`."""
    for hand in result.hand_landmarks:
        vision.drawing_utils.draw_landmarks(
            img,
            hand,
            vision.HandLandmarksConnections.HAND_CONNECTIONS,
            vision.drawing_styles.get_default_hand_landmarks_style(),
            vision.drawing_styles.get_default_hand_connections_style(),
        )
