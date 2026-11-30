import cv2
import mediapipe as mp

from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from visualization import draw_landmarks_on_image
from fonctions import ispinching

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

        annotated_image = draw_landmarks_on_image(rgb_frame, results)

        # Detection des gestes 
        if results.hand_landmarks :
            for i, hand_landmarks in enumerate(results.hand_landmarks):

                # 1. Geste reconnu par MediaPipe
                gesture = "No Gesture"
                color = (88, 205, 54)

                if results.gestures and results.gestures[i]:
                    gesture = results.gestures[i][0].category_name
                    color = (255,0,0)
                    if (gesture!="Closed_Fist" and gesture!="Pointing_Up"):
                        gesture="No Gesture"
                        color = (88, 205, 54)
                # 2. Détection personnalisée du pincement
                if ispinching(hand_landmarks):
                    gesture = "PINCH"
                    color = (255,0,0)
                # Get the top left corner of the detected hand's bounding box.
                height, width, _ = annotated_image.shape
                x_coordinates = [landmark.x for landmark in hand_landmarks]
                y_coordinates = [landmark.y for landmark in hand_landmarks]
                text_x = int(max(x_coordinates) * width)
                text_y = int(max(y_coordinates) * height) - MARGIN

                cv2.putText(
                    annotated_image,
                    gesture,
                    (text_x, text_y),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    color,
                    2
                )


        cv2.imshow("Detection des gestes", cv2.cvtColor(annotated_image, cv2.COLOR_RGB2BGR))

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

webcam.release()
cv2.destroyAllWindows()
