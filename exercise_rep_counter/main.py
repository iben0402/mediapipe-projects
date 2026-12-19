from shared.camera import Camera, show
from shared.pose import PoseDetector, draw_pose, count_angle
import cv2

EXERCISES = {
    "1": {"name": "Bicep curls", "sides": [(11, 13, 15), (12, 14, 16)], "straight": 150, "bent": 50},
    "2": {"name": "Squats", "sides": [(23, 25, 27), (24, 26, 28)], "straight": 160, "bent": 100},
    "3": {"name": "Sit-ups", "sides": [(11, 23, 25), (12, 24, 26)], "straight": 110, "bent": 70},
}

def side_visibility(pose, side):
    return min(pose[i].visibility for i in side)


def main():
    with Camera() as camera, PoseDetector() as detector:

        rep_count = 0
        sets_count = 0
        stage = None
        exercise = EXERCISES["1"]

        for img in camera:
            result = detector.detect(img)
            draw_pose(img, result)

            # count angle between shoulder, elbow and wrist
            if result.pose_landmarks:
                pose = result.pose_landmarks[0]
                h, w = img.shape[:2]

                side = max(exercise["sides"], key=lambda s: side_visibility(pose, s))
                a = (int(pose[side[0]].x * w), int(pose[side[0]].y * h))
                b = (int(pose[side[1]].x * w), int(pose[side[1]].y * h))
                c = (int(pose[side[2]].x * w), int(pose[side[2]].y * h))

                angle = count_angle(a, b, c)
                cv2.putText(img, str(int(angle)), b, cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 0, 255), 3)

                if angle > exercise["straight"]:
                    stage = "down"
                if angle < exercise["bent"] and stage == "down":
                    stage = "up"
                    if rep_count == 0:
                        sets_count += 1
                    rep_count += 1

            cv2.putText(img, f"Reps: {rep_count}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (209, 161, 94), 5)
            cv2.putText(img, f"Sets: {sets_count}", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (209, 161, 94), 5)
            cv2.putText(img, exercise["name"], (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (209, 161, 94), 3)

            for i, (number, option) in enumerate(EXERCISES.items()):
                cv2.putText(img, f"{number}: {option['name']}", (50, 200+i*50), cv2.FONT_HERSHEY_SIMPLEX, 1, (209, 161, 94), 3)
            

            key = show(img)
            if key == ord("q"):
                break
            if key == ord("r"):
                rep_count = 0
            if chr(key) in EXERCISES:
                exercise = EXERCISES[chr(key)]
                rep_count = 0
                sets_count = 0
                stage = None


if __name__ == "__main__":
    main()
