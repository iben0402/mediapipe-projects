from shared.camera import Camera, show
from shared.hands import HandDetector, draw_hands
import cv2
import numpy as np
import math

def is_finger_up(hand, tip, joint, w, h):
    wrist = (hand[0].x * w, hand[0].y * h)
    tip_point = (hand[tip].x * w, hand[tip].y * h)
    joint_point = (hand[joint].x * w, hand[joint].y * h)
    return math.dist(tip_point, wrist) > math.dist(joint_point, wrist)


def main():
    with Camera() as camera, HandDetector(num_hands=1) as detector:
        canvas = None
        prev = None
        for img in camera:
            if canvas is None:
                canvas = np.zeros_like(img)
            result = detector.detect(img)
            draw_hands(img, result)

            if result.hand_landmarks:
                hand = result.hand_landmarks[0]
                h, w = img.shape[:2]
                x = int(hand[8].x * w)
                y = int(hand[8].y * h)

                index_up = is_finger_up(hand, 8, 6, w, h)
                middle_up = is_finger_up(hand, 12, 10, w, h)

                if index_up and not middle_up:
                    if prev is not None:
                        cv2.line(canvas, prev, (x, y), (255, 0, 255), 8)
                    prev = (x, y)
                else:
                    prev = None
            else:
                prev = None

            mask = canvas.any(axis=2)
            img[mask] = canvas[mask]

            if show(img) == ord("q"):
                break


if __name__ == "__main__":
    main()
