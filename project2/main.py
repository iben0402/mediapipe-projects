from shared.camera import Camera, show
from shared.pose import PoseDetector, draw_pose, count_angle
import cv2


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


            if show(img) == ord("q"):
                break


if __name__ == "__main__":
    main()
