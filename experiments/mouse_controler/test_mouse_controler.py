import cv2
import mediapipe as mp

from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from fonctions_mouse_controler import move_mouse

MARGIN = 10 # pixels

# Configuration du modèle
options = vision.GestureRecognizerOptions(
    base_options=python.BaseOptions(
        model_asset_path="../../models/gesture_recognizer.task"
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
            index = results.hand_landmarks[0][8]
            move_mouse(index.x, index.y)

webcam.release()
