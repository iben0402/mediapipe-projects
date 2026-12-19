# 🏋️ Bicep Curl Counter

Stand side-on to your webcam, start curling, and let the app count your reps and sets.

It tracks your body in real time with [MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker), measures the angle of your elbow and adds a rep each time you go from a straight arm to a full curl. Half reps don't count.

## Run it

You need Python 3 and a webcam. From the root of the repository:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e .
python project3/main.py
```

On macOS, allow your terminal to use the camera when asked.

## How to use it

1. Stand side-on to the camera, with your shoulder, elbow and wrist in view.
2. Straighten your arm, then curl it all the way up.
3. Straighten it again before the next rep.
4. Press `r` when you finish a set. The rep counter goes back to zero, and your next rep starts a new set.

| Key | Action |
|---|---|
| `r` | Finish the set and reset the reps |
| `q` | Quit |

Click the camera window first if the keys don't respond.

You can face either way. The app measures whichever arm it sees better.

## How it works

1. **Find the body.** MediaPipe returns 33 landmarks for the person in each camera frame, each with a visibility score.
2. **Pick the arm.** The app compares the shoulder, elbow and wrist on both sides and uses the more visible arm.
3. **Measure the elbow angle.** A straight arm is close to 180°, and the number drops as you curl.
4. **Count the rep.** Above 150° the arm is "down". Dropping below 50° after that counts as one rep. Holding the curl doesn't add more, because the arm has to straighten first.
5. **Count the set.** The first rep after a reset adds a set, so pressing `r` twice never adds an empty one.

If your reps aren't being counted, adjust the 50° and 150° limits in `main.py` to match your range of motion.

Built with Python, MediaPipe and OpenCV.
