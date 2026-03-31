# import cv2
# import mediapipe as mp
# import numpy as np
# import time

# # Initialize MediaPipe Hands
# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
# mp_draw = mp.solutions.drawing_utils

# # Gesture tracking variables
# gesture_history = []  # Stores the last few detected gestures
# time_threshold = 2  # Time threshold for persistent unwanted gestures
# last_gesture_time = time.time()

# # Open webcam
# cap = cv2.VideoCapture(0)

# def detect_gesture(landmarks):
#     """Detects gestures based on hand landmarks."""
#     thumb_tip = np.array([landmarks[4].x, landmarks[4].y])
#     index_tip = np.array([landmarks[8].x, landmarks[8].y])
#     middle_tip = np.array([landmarks[12].x, landmarks[12].y])
#     ring_tip = np.array([landmarks[16].x, landmarks[16].y])
#     pinky_tip = np.array([landmarks[20].x, landmarks[20].y])

#     # Compute Euclidean distances
#     pinch_distance = np.linalg.norm(thumb_tip - index_tip)

#     # Gesture Classification
#     if pinch_distance < 0.05:
#         return "Pinch In"
#     elif pinch_distance > 0.1:
#         return "Pinch Out"
#     elif all(f.y < landmarks[0].y for f in [thumb_tip, index_tip, middle_tip, ring_tip, pinky_tip]):
#         return "Open Palm"
#     elif all(f.y > landmarks[0].y for f in [thumb_tip, index_tip, middle_tip, ring_tip, pinky_tip]):
#         return "Fist"
#     elif landmarks[4].y < landmarks[3].y and landmarks[8].y > landmarks[6].y:
#         return "Thumbs Up"
#     elif landmarks[4].y > landmarks[3].y and landmarks[8].y < landmarks[6].y:
#         return "Thumbs Down"
#     else:
#         return "Unrecognized"

# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         break

#     frame = cv2.flip(frame, 1)
#     rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     result = hands.process(rgb_frame)
    
#     current_gesture = "No Gesture"

#     if result.multi_hand_landmarks:
#         for hand_landmarks in result.multi_hand_landmarks:
#             mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
#             current_gesture = detect_gesture(hand_landmarks.landmark)

#     # Track gesture history
#     if current_gesture != "No Gesture":
#         if len(gesture_history) > 10:
#             gesture_history.pop(0)
#         gesture_history.append(current_gesture)

#     # Detect unwanted gestures based on time
#     if len(gesture_history) > 5 and all(g == gesture_history[0] for g in gesture_history):
#         if time.time() - last_gesture_time > time_threshold:
#             cv2.putText(frame, "Unwanted Gesture Detected!", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
#     else:
#         last_gesture_time = time.time()
    
#     cv2.putText(frame, f"Gesture: {current_gesture}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
#     cv2.imshow("Gesture Recognition", frame)
    
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

#version 2
# import cv2
# import mediapipe as mp
# import numpy as np
# import time

# # Initialize MediaPipe Hands
# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
# mp_draw = mp.solutions.drawing_utils

# # Gesture tracking variables
# gesture_history = []  # Stores the last few detected gestures
# time_threshold = 2  # Time threshold for persistent unwanted gestures
# last_gesture_time = time.time()

# # Open webcam
# cap = cv2.VideoCapture(0)

# def detect_gesture(landmarks):
#     """Detects gestures based on hand landmarks."""
#     thumb_tip = landmarks[4]
#     index_tip = landmarks[8]
#     middle_tip = landmarks[12]
#     ring_tip = landmarks[16]
#     pinky_tip = landmarks[20]

#     # Compute Euclidean distances
#     pinch_distance = np.linalg.norm(np.array([thumb_tip.x, thumb_tip.y]) - np.array([index_tip.x, index_tip.y]))

#     # Gesture Classification
#     if pinch_distance < 0.05:
#         return "Pinch In"
#     elif pinch_distance > 0.1:
#         return "Pinch Out"
#     elif all(f.y < landmarks[0].y for f in [thumb_tip, index_tip, middle_tip, ring_tip, pinky_tip]):
#         return "Open Palm"
#     elif all(f.y > landmarks[0].y for f in [thumb_tip, index_tip, middle_tip, ring_tip, pinky_tip]):
#         return "Fist"
#     elif thumb_tip.y < landmarks[3].y and index_tip.y > landmarks[6].y:
#         return "Thumbs Up"
#     elif thumb_tip.y > landmarks[3].y and index_tip.y < landmarks[6].y:
#         return "Thumbs Down"
#     else:
#         return "Unrecognized"

# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         break

#     frame = cv2.flip(frame, 1)
#     rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     result = hands.process(rgb_frame)
    
#     current_gesture = "No Gesture"

#     if result.multi_hand_landmarks:
#         for hand_landmarks in result.multi_hand_landmarks:
#             mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
#             current_gesture = detect_gesture(hand_landmarks.landmark)

#     # Track gesture history
#     if current_gesture != "No Gesture":
#         if len(gesture_history) > 10:
#             gesture_history.pop(0)
#         gesture_history.append(current_gesture)

#     # Detect unwanted gestures based on time
#     if len(gesture_history) > 5 and all(g == gesture_history[0] for g in gesture_history):
#         if time.time() - last_gesture_time < time_threshold:
#             cv2.putText(frame, "Unwanted Gesture Detected!", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
#     else:
#         last_gesture_time = time.time()
    
#     cv2.putText(frame, f"Gesture: {current_gesture}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
#     cv2.imshow("Gesture Recognition", frame)
    
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

# version 3
# import cv2
# import mediapipe as mp
# import time

# target_gestures = {
#     "Fist": lambda lm: all(lm[i].y > lm[i - 3].y for i in [8, 12, 16, 20]),
#     "Open Palm": lambda lm: all(lm[i].y < lm[i - 3].y for i in [8, 12, 16, 20]),
#     "Thumbs Up": lambda lm: lm[4].y < lm[3].y and all(lm[i].y > lm[i - 3].y for i in [8, 12, 16, 20]),
#     "Thumbs Down": lambda lm: lm[4].y > lm[3].y and all(lm[i].y > lm[i - 3].y for i in [8, 12, 16, 20]),
#     "One-Finger Pointing Up": lambda lm: lm[8].y < lm[6].y and all(lm[i].y > lm[i - 3].y for i in [12, 16, 20]),
#     "Two-Finger Pointing": lambda lm: lm[8].y < lm[6].y and lm[12].y < lm[10].y and all(lm[i].y > lm[i - 3].y for i in [16, 20])
# }

# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
# mp_draw = mp.solutions.drawing_utils

# cap = cv2.VideoCapture(0)
# last_gesture = "Unrecognized"
# gesture_start_time = 0
# unrecognized_threshold = 1  # seconds

# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         break

#     frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     results = hands.process(frame_rgb)
    
#     current_gesture = "Unrecognized"
#     if results.multi_hand_landmarks:
#         for hand_landmarks in results.multi_hand_landmarks:
#             landmarks = hand_landmarks.landmark
#             for gesture, condition in target_gestures.items():
#                 if condition(landmarks):
#                     current_gesture = gesture
#                     break
#             mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
    
#     if current_gesture != last_gesture:
#         last_gesture = current_gesture
#         gesture_start_time = time.time()
#     else:
#         elapsed_time = time.time() - gesture_start_time
#         if elapsed_time < unrecognized_threshold and current_gesture == "Unrecognized":
#             current_gesture = last_gesture
    
#     cv2.putText(frame, f"Gesture: {current_gesture}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
#     cv2.imshow("Gesture Recognition", frame)
    
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

# version 4
# import cv2
# import mediapipe as mp
# import time

# target_gestures = {
#     "Fist": lambda lm: all(lm[i].y > lm[i - 3].y for i in [8, 12, 16, 20]),
#     "Open Palm": lambda lm: all(lm[i].y < lm[i - 3].y for i in [8, 12, 16, 20]),
#     "Thumbs Up": lambda lm: lm[4].y < lm[3].y and all(lm[i].y > lm[6].y for i in [8, 12, 16, 20]),
#     "Thumbs Down": lambda lm: lm[4].y > lm[3].y and all(lm[i].y > lm[6].y for i in [8, 12, 16, 20]),
#     "One-Finger Pointing Up": lambda lm: lm[8].y < lm[6].y and all(lm[i].y > lm[6].y for i in [12, 16, 20]),
#     # "Two-Finger Pointing": lambda lm: lm[8].y < lm[6].y and lm[12].y < lm[10].y and all(lm[i].y > lm[6].y for i in [16, 20]),
#     "One-Finger Pointing Down": lambda lm: lm[8].y > lm[6].y and all(lm[i].y < lm[6].y for i in [12, 16, 20])
# }

# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
# mp_draw = mp.solutions.drawing_utils

# cap = cv2.VideoCapture(0)
# last_gesture = "Unrecognized"
# gesture_start_time = 0
# unrecognized_threshold = 5 # seconds

# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         break

#     frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     results = hands.process(frame_rgb)
    
#     current_gesture = "Unrecognized"
#     if results.multi_hand_landmarks:
#         for hand_landmarks in results.multi_hand_landmarks:
#             landmarks = hand_landmarks.landmark
#             for gesture, condition in target_gestures.items():
#                 if condition(landmarks):
#                     current_gesture = gesture
#                     break
#             mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
    
#     if current_gesture != last_gesture:
#         last_gesture = current_gesture
#         gesture_start_time = time.time()
#     else:
#         elapsed_time = time.time() - gesture_start_time
#         if elapsed_time > unrecognized_threshold and current_gesture == "Unrecognized":
#             current_gesture = last_gesture
    
#     cv2.putText(frame, f"Gesture: {current_gesture}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
#     cv2.imshow("Gesture Recognition", frame)
    
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

# version 5
# import cv2
# import mediapipe as mp
# import time

# target_gestures = {
#     "Fist": lambda lm: all(lm[i].y > lm[i - 3].y for i in [8, 12, 16, 20]),
#     "Open Palm": lambda lm: all(lm[i].y < lm[i - 3].y for i in [8, 12, 16, 20]),
#     "Thumbs Up": lambda lm: lm[4].y < lm[3].y and all(lm[i].y > lm[6].y for i in [8, 12, 16, 20]),
#     "Thumbs Down": lambda lm: lm[4].y > lm[3].y and all(lm[i].y > lm[6].y for i in [8, 12, 16, 20]),
#     "One-Finger Pointing Up": lambda lm: lm[8].y < lm[6].y and all(lm[i].y > lm[6].y for i in [12, 16, 20]),
#     "Two-Finger Pointing": lambda lm: lm[8].y < lm[6].y and lm[12].y < lm[10].y and all(lm[i].y > lm[6].y for i in [16, 20]),
#     "One-Finger Pointing Down": lambda lm: lm[8].y > lm[6].y and all(lm[i].y < lm[6].y for i in [12, 16, 20])
# }

# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
# mp_draw = mp.solutions.drawing_utils

# cap = cv2.VideoCapture(0)
# last_gesture = "Unrecognized"
# gesture_start_time = 0
# unrecognized_threshold = 4  # seconds

# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         break

#     frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     results = hands.process(frame_rgb)
    
#     current_gesture = "Unrecognized"
#     if results.multi_hand_landmarks:
#         for hand_landmarks in results.multi_hand_landmarks:
#             landmarks = hand_landmarks.landmark
#             for gesture, condition in target_gestures.items():
#                 if condition(landmarks):
#                     current_gesture = gesture
#                     break
#             mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
    
#     if current_gesture != last_gesture:
#         last_gesture = current_gesture
#         gesture_start_time = time.time()
#     else:
#         elapsed_time = time.time() - gesture_start_time
#         if elapsed_time > unrecognized_threshold:
#             current_gesture = "Unwanted Gesture"
    
#     cv2.putText(frame, f"Gesture: {current_gesture}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
#     cv2.imshow("Gesture Recognition", frame)
    
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

# version 6
# import cv2
# import mediapipe as mp
# import time

# target_gestures = {
#     "Fist": lambda lm: all(lm[i].y > lm[i - 3].y for i in [8, 12, 16, 20]),
#     "Open Palm": lambda lm: all(lm[i].y < lm[i - 3].y for i in [8, 12, 16, 20]),
#     "Thumbs Up": lambda lm: lm[4].y < lm[3].y and all(lm[i].y > lm[6].y for i in [8, 12, 16, 20]),
#     "Thumbs Down": lambda lm: lm[4].y > lm[3].y and all(lm[i].y < lm[6].y for i in [8, 12, 16, 20]),
#     "One-Finger Pointing Up": lambda lm: lm[8].y < lm[6].y and all(lm[i].y > lm[6].y for i in [12, 16, 20]),
#     "Two-Finger Pointing": lambda lm: lm[8].y < lm[6].y and lm[12].y < lm[10].y and all(lm[i].y > lm[6].y for i in [16, 20]),
#     "One-Finger Pointing Down": lambda lm: lm[8].y > lm[6].y and all(lm[i].y < lm[6].y for i in [12, 16, 20])
# }

# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
# mp_draw = mp.solutions.drawing_utils

# cap = cv2.VideoCapture(0)
# last_gesture = "Unrecognized"
# gesture_start_time = 0
# unrecognized_threshold = 4 # seconds

# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         break

#     frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     results = hands.process(frame_rgb)
    
#     current_gesture = "Unrecognized"
#     if results.multi_hand_landmarks:
#         for hand_landmarks in results.multi_hand_landmarks:
#             landmarks = hand_landmarks.landmark
#             for gesture, condition in target_gestures.items():
#                 if condition(landmarks):
#                     current_gesture = gesture
#                     break
#             mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
    
#     if current_gesture != last_gesture:
#         last_gesture = current_gesture
#         gesture_start_time = time.time()
#     else:
#         elapsed_time = time.time() - gesture_start_time
#         if elapsed_time > unrecognized_threshold:
#             current_gesture = "Unwanted Gesture"
    
#     cv2.putText(frame, f"Gesture: {current_gesture}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
#     cv2.imshow("Gesture Recognition", frame)
    
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

# version 7
# import cv2
# import mediapipe as mp
# import time

# target_gestures = {
#     "Fist": lambda lm: all(lm[i].y > lm[i - 3].y for i in [8, 12, 16, 20]),
#     "Open Palm": lambda lm: all(lm[i].y < lm[i - 3].y for i in [8, 12, 16, 20]),
#     "Thumbs Up": lambda lm: lm[4].y < lm[3].y and all(lm[i].y > lm[6].y for i in [8, 12, 16, 20]),
#     "Thumbs Down": lambda lm: lm[4].y > lm[3].y and all(lm[i].y < lm[6].y for i in [8, 12, 16, 20]),
#     "One-Finger Pointing Up": lambda lm: lm[8].y < lm[6].y and all(lm[i].y > lm[6].y for i in [12, 16, 20]),
#     "Two-Finger Pointing": lambda lm: lm[8].y < lm[6].y and lm[12].y < lm[10].y and all(lm[i].y > lm[6].y for i in [16, 20]),
#     "One-Finger Pointing Down": lambda lm: lm[8].y > lm[6].y and all(lm[i].y < lm[6].y for i in [12, 16, 20])
# }

# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
# mp_draw = mp.solutions.drawing_utils

# cap = cv2.VideoCapture(0)
# last_gesture = "Unrecognized"
# gesture_start_time = 0
# unrecognized_threshold = 4  # seconds

# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret:
#         break

#     frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#     results = hands.process(frame_rgb)
    
#     current_gesture = "Unrecognized"
#     if results.multi_hand_landmarks:
#         for hand_landmarks in results.multi_hand_landmarks:
#             landmarks = hand_landmarks.landmark
#             for gesture, condition in target_gestures.items():
#                 if condition(landmarks):
#                     current_gesture = gesture
#                     break
#             mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
    
#     if current_gesture != last_gesture:
#         last_gesture = current_gesture
#         gesture_start_time = time.time()
#     else:
#         elapsed_time = time.time() - gesture_start_time
#         if elapsed_time > unrecognized_threshold:
#             current_gesture = "Unwanted Gesture"
    
#     cv2.putText(frame, f"Gesture: {current_gesture}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
#     cv2.imshow("Gesture Recognition", frame)
    
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

# # version 8
import cv2
import mediapipe as mp
import time
import pyautogui
import os

target_gestures = {
    "Fist": lambda lm: all(lm[i].y > lm[i - 3].y for i in [8, 12, 16, 20]),
    "Open Palm": lambda lm: all(lm[i].y < lm[i - 3].y for i in [8, 12, 16, 20]),
    "Thumbs Up": lambda lm: lm[4].y < lm[3].y and all(lm[i].y > lm[6].y for i in [8, 12, 16, 20]),
    "One-Finger Pointing Up": lambda lm: lm[8].y < lm[6].y and all(lm[i].y > lm[6].y for i in [12, 16, 20]),
    "Two-Finger Pointing": lambda lm: lm[8].y < lm[6].y and lm[12].y < lm[10].y and all(lm[i].y > lm[6].y for i in [16, 20])
}

gesture_actions = {
    "Fist": lambda: pyautogui.hotkey("win", "down"),  # Minimize window
    "Open Palm": lambda: pyautogui.hotkey("win", "up"),  # Maximize window
    "Thumbs Up": lambda: pyautogui.hotkey("ctrl", "t"),  # Open new browser tab
    "One-Finger Pointing Up": lambda:pyautogui.press("volumedown"),  # Decrease volume slowly
    "Two-Finger Pointing": lambda: pyautogui.press("volumeup")  # Increase volume slowly
}

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
last_gesture = "Unrecognized"
gesture_start_time = 0
unrecognized_threshold = 4  # Increased to 4 seconds

# def perform_action(gesture):
#     if gesture in gesture_actions:
#         gesture_actions[gesture]()
        
import time

# Dictionary to store last execution time for each gesture
last_execution_time = {}

# Cooldown duration in seconds
cooldown_duration = 4 

def perform_action(gesture_name):
    global last_execution_time

    current_time = time.time()  # Get the current time

    # Check if the gesture was performed recently
    if gesture_name in last_execution_time:
        if current_time - last_execution_time[gesture_name] < cooldown_duration:
            return  # Skip execution if cooldown time hasn't passed

    # Update last execution time
    last_execution_time[gesture_name] = current_time

    # Perform the corresponding action
    if gesture_name == "Fist":
        print("Minimizing window...")
        # Add code to minimize the window
    elif gesture_name == "Open Palm":
        print("Maximizing window...")
        # Add code to maximize the window
    elif gesture_name == "Thumbs Up":
        print("Opening a browser...")
        # Example action: Open browser
    elif gesture_name == "One-Finger Pointing Up":
        print("Decreasing volume...")
        # Add code to decrease volume
    elif gesture_name == "Two-Finger Pointing":
        print("Increasing volume...")
        # Add code to increase volume
        
    # gesture_actions[gesture_name]()  # Call the action associated with the gesture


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
    
    # if current_gesture != last_gesture:
    #     last_gesture = current_gesture
    #     gesture_start_time = time.time()
    # else:
    #     elapsed_time = time.time() - gesture_start_time
    #     if elapsed_time > unrecognized_threshold:
    #         current_gesture = "Unwanted Gesture"
    #     else:
    #         # perform_action(current_gesture)
    #         print(f"Performing action for: {current_gesture}")
    if current_gesture != last_gesture:
        last_gesture = current_gesture
        gesture_start_time = time.time()
        last_action_time = 0  # Reset action timer when a new gesture is detected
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
