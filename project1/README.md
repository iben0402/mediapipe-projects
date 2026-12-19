# ☝️ Air Drawing

Draw in the air with your finger. Your webcam is the canvas, your index finger is the brush.

The app tracks your hand in real time with [MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker) and paints a line wherever your fingertip goes.

## Controls

| Gesture / key | Action |
|---|---|
| ☝️ Index finger up | Draw |
| ✌️ Index and middle fingers up | Lift the brush and move without drawing |
| ✊ Fist | Lift the brush |
| `q` | Quit |

## Run it

You need Python 3 and a webcam. From the root of the repository:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e .
python project1/main.py
```

On macOS, allow your terminal to use the camera when asked.

## How it works

1. **Find the hand.** MediaPipe returns 21 landmarks for the hand in each camera frame.
2. **Read the gesture.** A finger counts as "up" when its tip is farther from the wrist than its middle joint. This works even when the hand is tilted.
3. **Draw.** Each new fingertip position is joined to the previous one with a line on a separate canvas, so the drawing stays when the next frame arrives.
4. **Combine.** The canvas is laid over the live camera image.

Built with Python, MediaPipe, OpenCV and NumPy.
