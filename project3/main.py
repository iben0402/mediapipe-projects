from shared.camera import Camera, show
from shared.pose import PoseDetector, draw_pose, count_angle
import cv2

ARMS = [(11, 13, 15), (12, 14, 16)]  # bark, łokieć, nadgarstek

def arm_visibility(pose, arm):
    return min(pose[i].visibility for i in arm)


def main():
    with Camera() as camera, PoseDetector() as detector:

        rep_count = 0
        sets_count = 0
        stage = None

        for img in camera:
            result = detector.detect(img)
            draw_pose(img, result)

            # count angle between shoulder, elbow and wrist
            if result.pose_landmarks:
                pose = result.pose_landmarks[0]
                h, w = img.shape[:2]

                arm = max(ARMS, key=lambda a: arm_visibility(pose, a))
                shoulder = (int(pose[arm[0]].x * w), int(pose[arm[0]].y * h))
                elbow = (int(pose[arm[1]].x * w), int(pose[arm[1]].y * h))
                wrist = (int(pose[arm[2]].x * w), int(pose[arm[2]].y * h))

                angle = count_angle(shoulder, elbow, wrist)
                cv2.putText(img, str(int(angle)), elbow, cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 0, 255), 3)

                if angle > 150:
                    stage = "down"
                if angle < 50 and stage == "down":
                    stage = "up"
                    if rep_count == 0:
                        sets_count += 1
                    rep_count += 1

            cv2.putText(img, f"Reps: {rep_count}", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 3, (255, 0, 255), 5)
            cv2.putText(img, f"Sets: {sets_count}", (50, 300), cv2.FONT_HERSHEY_SIMPLEX, 3, (255, 0, 255), 5)

            key = show(img)
            if key == ord("q"):
                break
            if key == ord("r"):
                rep_count = 0


if __name__ == "__main__":
    main()
