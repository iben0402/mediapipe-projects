from shared.camera import Camera, show
from shared.hands import HandDetector, draw_hands


def main():
    with Camera() as camera, HandDetector() as detector:
        for img in camera:
            result = detector.detect(img)
            draw_hands(img, result)

            if not show(img):
                break


if __name__ == "__main__":
    main()
