# mediapipe-projects

Small computer vision experiments with a webcam, built in Python with [MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/guide) and OpenCV. Each one tracks your hand or body in real time and does something fun or useful with it.

## Projects

| Project | What it does | Tracks |
|---|---|---|
| ☝️ [Air Drawing](project1) | Draw on the screen by moving your index finger in the air | Hand |
| 💪 [Elbow Angle Tracker](project2) | Shows the angle of your elbow live as you bend your arm | Body |
| 🏋️ [Bicep Curl Counter](project3) | Counts your reps and sets while you do bicep curls | Body |
| 🔢 [Exercise Rep Counter](exercise_rep_counter) | Counts reps and sets for bicep curls, squats and sit-ups | Body |

Each project has its own README with the controls and an explanation of how it works.

## Getting started

You need Python 3 and a webcam.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e .
```

Then run any project from the root of the repository:

```bash
python project1/main.py
```

On macOS, allow your terminal to use the camera when asked. Press `q` in the camera window to quit.

## Structure

The projects share their camera and tracking code, so each `main.py` contains only its own logic.

```
shared/
  camera.py    webcam input and the preview window
  hands.py     hand detection and drawing
  pose.py      body detection, drawing and joint angles
project1/      Air Drawing
project2/      Elbow Angle Tracker
project3/      Bicep Curl Counter
exercise_rep_counter/  Exercise Rep Counter
default_loop.py  starting template for a new project
```

The MediaPipe models are included in `shared/`, so there is nothing else to download.
