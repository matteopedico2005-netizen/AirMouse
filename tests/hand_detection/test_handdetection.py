import cv2
import mediapipe as mp

from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from visualization import draw_landmarks_on_image

# Configuration du modèle
options = vision.HandLandmarkerOptions(
    base_options=python.BaseOptions(
        model_asset_path="../../models/hand_landmarker.task"
    ),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=2 # le nombre de mains que l'on veut detecter 
)

webcam = cv2.VideoCapture(0)

if not webcam.isOpened():
    print("Erreur : impossible d'ouvrir la webcam.")
    exit()

print("Webcam ouverte.")

with vision.HandLandmarker.create_from_options(options) as detector:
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

        results = detector.detect_for_video(
            mp_image, timestamp_ms
        )

        annotated_image = draw_landmarks_on_image(rgb_frame, results)

        cv2.imshow("Detection des mains", cv2.cvtColor(annotated_image, cv2.COLOR_RGB2BGR))

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

webcam.release()
cv2.destroyAllWindows()
