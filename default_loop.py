# TEMPLATE LOOP FOR DETECTING POSE AND DRAWING IT
from shared.camera import Camera, show
from shared.pose import PoseDetector, draw_pose

def main():
    with Camera() as camera, PoseDetector() as detector:
        for img in camera:
            result = detector.detect(img)
            draw_pose(img, result)

            if show(img) == ord("q"):
                break


if __name__ == "__main__":
    main()
