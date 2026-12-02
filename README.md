
<div align="center">

  <img src="assets/icon.jpg" alt="AirMouse icon" width="160" />

  # AirMouse🖱️

  **Control your Mac with nothing but your hands.**

  Control your mouse using hand gestures captured through your webcam.

  <p>
    <img src="https://img.shields.io/badge/Platform-macOS-black?logo=apple" alt="Platform: macOS" />
    <img src="https://img.shields.io/badge/Language-Python-blue?logo=python" alt="Language: Python" />
    <img src="https://img.shields.io/badge/Computer%20Vision-MediaPipe-0097A7" alt="Computer vision: MediaPipe" />
  </p>

</div>

---

## Features

- **Hand tracking** — Detect hand landmarks in real time using MediaPipe.
- **Gesture recognition** — Recognize supported hand gestures.
- **Mouse control** — Move the cursor using hand movements.
- **Gesture-based interactions** — Trigger mouse actions using recognized gestures.

## Installation

### Requirements

- macOS
- Python 3
- A working webcam

### 1. Clone the repository

```bash
git clone https://github.com/matteopedico1423/AirMouse.git
cd AirMouse
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure permissions

Allow camera access and, if required, mouse control permissions in macOS System Settings under **Privacy & Security**.

## Usage

Launch the main Python script from the project root.

```bash
cd src
python3 main.py
```


Position your hand in front of the webcam and use the supported gestures to control the mouse.

## How to Control

| Gesture | Action |
| :--- | :--- |
| ☝ **1 Finger (Index)** | Move Cursor |
| 🤏 **Pinch (Index + Thumb)** | Left Click |
| ✌ **2 Fingers (Vertical)** | Scroll Up / Down |
|✊ **Palm** | Quit Application (Cmd+Q) |

## How it works

1. **Image capture** — OpenCV captures frames from the webcam.
2. **Hand tracking** — MediaPipe detects the hand and identifies its landmarks.
3. **Gesture recognition** — The application recognizes supported hand gestures.
4. **Movement processing** — Hand coordinates are processed to interpret movements.
5. **Mouse control** — PyAutoGUI executes the corresponding mouse actions.

## Technologies

| Technology | Purpose |
| --- | --- |
| Python | Application logic |
| OpenCV | Webcam capture and image processing |
| MediaPipe | Hand tracking and gesture recognition |
| PyAutoGUI | Mouse automation |

## Project Structure

```text
AirMouse/
├── assets/
├── experiments/
├── models/
│   ├── gesture_recognizer.task
│   └── hand_landmarker.task
├── src/
│   ├── fonctions.py
│   ├── gesture_detection.py
│   └── main.py
├── requirements.txt
├── .gitignore
└── README.md
```
If you want to see deeply how it works, please launch the gesturedetection file like this :

```bash
cd experiments/gesture_detection
python3 gesturedetection.py
```
You will see how the computer reacts with your hands ! 
<p align="center">
  <img src="assets/demo.gif" alt="AirMouse demonstration" width="600">
</p>
## Acknowledgments

- [OpenCV](https://opencv.org/)
- [MediaPipe](https://github.com/google-ai-edge/mediapipe)
- [PyAutoGUI](https://github.com/asweigart/pyautogui)

---

<div align="center">

  **Built with Python. Controlled by gestures. © Matteo Pedico**

</div>
