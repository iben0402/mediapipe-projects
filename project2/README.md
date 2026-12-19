# 💪 Elbow Angle Tracker

Bend your arm and watch the angle change live on screen.

The app finds your body in the webcam image with [MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker), draws a skeleton over it and shows the angle of your elbow in degrees.

A straight arm is close to 180°. The more you bend it, the smaller the number gets.

## Run it

You need Python 3 and a webcam. From the root of the repository:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e .
python project2/main.py
```

On macOS, allow your terminal to use the camera when asked. Press `q` to quit.

## Tips

- Step back until your shoulder, elbow and wrist are all visible.
- Use your **right** arm. The image is mirrored, so this is the arm the app measures.
- Keep your arm side-on to the camera. The angle is measured on the flat image, so it is less accurate when your arm points towards the lens.

## How it works

1. **Find the body.** MediaPipe returns 33 landmarks for the person in each camera frame.
2. **Pick three points.** The app uses the shoulder, elbow and wrist.
3. **Measure the angle.** `atan2` gives the direction from the elbow to each of the other two points. The difference between the directions is the elbow angle.
4. **Show it.** The number is drawn next to the elbow.

Built with Python, MediaPipe and OpenCV.
