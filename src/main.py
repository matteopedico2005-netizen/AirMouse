import cv2
import mediapipe as mp

from pathlib import Path
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from fonctions import *
from gesture_detection import gesture

previous_y = None
scroll_accumulator = 0.0
SCROLL_THRESHOLD = 0.015

MARGIN = 10 # pixels

# Configuration du modèle
model_path = Path(__file__).resolve().parent.parent / "models" / "gesture_recognizer.task"
options = vision.GestureRecognizerOptions(
    base_options=python.BaseOptions(
        model_asset_path=str(model_path)
    ),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=2
)

webcam = cv2.VideoCapture(0)

if not webcam.isOpened():
    print("Erreur : impossible d'ouvrir la webcam.")
    exit()

print("Webcam ouverte.")


with vision.GestureRecognizer.create_from_options(options) as detector:
    while True:
        ret, frame = webcam.read()

        if not ret:
            print("Erreur de lecture de la webcam.")
            break

        # Mode miroir
        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        # OpenCV BGR -> MediaPipe RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # Détection des mains
        timestamp_ms = int(
            cv2.getTickCount() * 1000 / cv2.getTickFrequency()
        )

        results = detector.recognize_for_video(
            mp_image, timestamp_ms
        )

        # Contrôle du pointeur 
        if results.hand_landmarks:
            curent_gesture=gesture(results)

            if curent_gesture=="CF":
                break
            elif curent_gesture=="PINCH":
                click()
            elif curent_gesture == "V":
                # Landmark 9 : base du majeur car relativement stable
                current_y = results.hand_landmarks[0][9].y

                if previous_y is not None:
                    # Scroll dans le sens anti-logique
                    delta_y = -(previous_y - current_y)
                    scroll_accumulator += delta_y

                    while scroll_accumulator >= SCROLL_THRESHOLD:
                        pyautogui.scroll(1)
                        scroll_accumulator -= SCROLL_THRESHOLD

                    while scroll_accumulator <= -SCROLL_THRESHOLD:
                        pyautogui.scroll(-1)
                        scroll_accumulator += SCROLL_THRESHOLD

                previous_y = current_y

            else:
                previous_y = None
                scroll_accumulator = 0.0

                index = results.hand_landmarks[0][8]
                move_mouse(index.x, index.y)
    
webcam.release()