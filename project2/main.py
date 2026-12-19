from shared.camera import Camera, show
from shared.pose import PoseDetector, draw_pose
import cv2
import math

def count_angle(a, b, c):
    """Angle on point b, in (0, 180) degrees"""
    ba = math.atan2(a[1] - b[1], a[0] - b[0])
    bc = math.atan2(c[1] - b[1], c[0] - b[0])
    deg = abs(math.degrees(ba - bc))
    return 360 - deg if deg > 180 else deg


def main():
    with Camera() as camera, PoseDetector() as detector:
        for img in camera:
            result = detector.detect(img)
            draw_pose(img, result)

            # count angle between shoulder, elbow and wrist
            if result.pose_landmarks:
                pose = result.pose_landmarks[0]
                h, w = img.shape[:2]
                shoulder = (int(pose[11].x * w), int(pose[11].y * h))
                elbow = (int(pose[13].x * w), int(pose[13].y * h))
                wrist = (int(pose[15].x * w), int(pose[15].y * h))

                angle = count_angle(shoulder, elbow, wrist)
            
                cv2.putText(img, str(int(angle)), elbow, cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 0, 255), 3)


            if not show(img):
                break


if __name__ == "__main__":
    main()
