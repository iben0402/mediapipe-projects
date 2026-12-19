# 🔢 Exercise Rep Counter

Pick an exercise, stand side-on to your webcam and work out. The app counts your reps and sets.

It tracks your body in real time with [MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker) and measures the angle of the joint that does the work. A rep counts only when you go from fully straight to fully bent, so half reps don't add up.

## Exercises

| Key | Exercise | Joint measured | Straight | Bent |
|---|---|---|---|---|
| `1` | Bicep curls | Elbow | above 150° | below 50° |
| `2` | Squats | Knee | above 160° | below 100° |
| `3` | Sit-ups | Hip | above 110° | below 70° |

## Run it

You need Python 3 and a webcam. From the root of the repository:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e .
python exercise_rep_counter/main.py
```

On macOS, allow your terminal to use the camera when asked.

## Controls

| Key | Action |
|---|---|
| `1` `2` `3` | Choose an exercise and reset both counters |
| `r` | Finish the set and reset the reps |
| `q` | Quit |

The app starts with bicep curls. Click the camera window first if the keys don't respond.

## Camera setup

- Stay side-on to the camera. You can face either way, because the app measures the side it sees better.
- **Bicep curls:** keep your shoulder, elbow and wrist in view.
- **Squats:** step back until the camera sees you from hips to feet.
- **Sit-ups:** place the camera low and lie side-on to it, with your knees bent.

## How it works

1. **Find the body.** MediaPipe returns 33 landmarks for the person in each camera frame, each with a visibility score.
2. **Pick the side.** The app uses the side of the body whose three landmarks are more visible.
3. **Measure the angle.** The three landmarks form an angle at the elbow, knee or hip.
4. **Count the rep.** The joint has to straighten first and then bend past the limit. Holding the bent position doesn't add more.
5. **Count the set.** The first rep after a reset starts a new set, so pressing `r` twice never adds an empty one.

## Add your own exercise

Each exercise is one line in `EXERCISES` in `main.py`. For example, push-ups:

```python
"4": {"name": "Push-ups", "sides": [(11, 13, 15), (12, 14, 16)], "straight": 150, "bent": 90},
```

`sides` holds the three [landmark numbers](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker) for the left and right side, with the measured joint in the middle. If your reps aren't being counted, adjust `straight` and `bent` to match your range of motion.

Built with Python, MediaPipe and OpenCV.
