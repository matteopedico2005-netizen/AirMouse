from fonctions import *

def gesture(results):
    for i, hand_landmarks in enumerate(results.hand_landmarks):
        current_gesture = "NG"

        if results.gestures and results.gestures[i]:
            current_gesture = results.gestures[i][0].category_name
            if current_gesture == "Closed_Fist":
                current_gesture = "CF"
            elif current_gesture == "Victory":
                current_gesture = "V"
            else :
                current_gesture = "NG"

        if ispinching(hand_landmarks):
            current_gesture = "PINCH"

        return current_gesture

    return "NG"
        