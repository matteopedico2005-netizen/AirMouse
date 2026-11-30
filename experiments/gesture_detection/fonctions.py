import math

# Calculer la distance entre 2 landmarks
def calculate_distance(point_a, point_b):
    return math.sqrt(
        (point_a.x - point_b.x) ** 2
        + (point_a.y - point_b.y) ** 2
    )

def ispinching(hand_landmark):
    thumb=hand_landmark[4]
    index=hand_landmark[8]
    return (calculate_distance(thumb,index)<0.035)

