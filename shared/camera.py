import time

import cv2


class Camera:
    """Kamera, po której można iterować: `for img in camera`."""

    def __init__(self, index=0, width=1280, height=720, mirror=True):
        self.mirror = mirror
        self.cap = cv2.VideoCapture(index)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

    def read(self, retries=5):
        """Zwraca klatkę albo None, jeśli kamera nie odpowiada."""
        success, img = self.cap.read()
        while not success and retries > 0:
            time.sleep(0.2)
            success, img = self.cap.read()
            retries -= 1
        if not success:
            return None
        return cv2.flip(img, 1) if self.mirror else img

    def __iter__(self):
        while (img := self.read()) is not None:
            yield img
        print("Failed to read camera")

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.cap.release()
        cv2.destroyAllWindows()


def show(img, title="Image"):
    """Wyświetla klatkę. Zwraca False, gdy wciśnięto `q`."""
    cv2.imshow(title, img)
    return cv2.waitKey(1) & 0xFF != ord("q")
