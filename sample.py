import cv2
import mediapipe as mp
import time

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5)

cap = cv2.VideoCapture(0)

target_gestures = {
    "Fist": lambda lm: all(lm[i].y > lm[i - 3].y for i in [8, 12, 16, 20]),
    "Open Palm": lambda lm: all(lm[i].y < lm[i - 3].y for i in [8, 12, 16, 20]),
    "Thumbs Up": lambda lm: lm[4].y < lm[3].y and all(lm[i].y > lm[6].y for i in [8, 12, 16, 20]),
    "One-Finger Pointing Up": lambda lm: lm[8].y < lm[6].y and all(lm[i].y > lm[6].y for i in [12, 16, 20]),
    "Two-Finger Pointing": lambda lm: lm[8].y < lm[6].y and lm[12].y < lm[10].y and all(lm[i].y > lm[6].y for i in [16, 20])
}

def perform_action(gesture):
    print(f"Performing action for: {gesture}")
    # Add specific actions for each gesture here

last_gesture = ""
gesture_start_time = 0
last_action_time = time.time()  # Initialize last action time
unrecognized_threshold = 4  # Threshold for unwanted gestures

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)

    current_gesture = "Unrecognized"
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            landmarks = hand_landmarks.landmark
            for gesture, condition in target_gestures.items():
                if condition(landmarks):
                    current_gesture = gesture
                    break
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    if current_gesture != last_gesture:
        last_gesture = current_gesture
        gesture_start_time = time.time()
        last_action_time = time.time()  # Reset action timer when a new gesture is detected
    else:
        elapsed_time = time.time() - gesture_start_time
        action_elapsed_time = time.time() - last_action_time  # Time since last action

        if elapsed_time > unrecognized_threshold:
            current_gesture = "Unwanted Gesture"
        else:
            if action_elapsed_time >= 2:  # Only perform action if 2 seconds have passed
                perform_action(current_gesture)
                last_action_time = time.time()  # Update the last action time
            print(f"Performing action for: {current_gesture}")

    cv2.putText(frame, f"Gesture: {current_gesture}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("Gesture Recognition", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()