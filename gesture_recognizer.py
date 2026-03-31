import cv2
import mediapipe as mp
import pyautogui

# Initialize MediaPipe Hands module
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_drawing = mp.solutions.drawing_utils

# Movement threshold for left/right detection
MOVEMENT_THRESHOLD = 0.03  # Adjusted to a smaller value for better sensitivity

def detect_gesture(hand_landmarks, prev_palm_x):
    """Detects hand gestures based on landmark positions."""
    # Get landmark positions
    index_tip = hand_landmarks.landmark[8]  # Index finger tip
    middle_tip = hand_landmarks.landmark[12]  # Middle finger tip
    ring_tip = hand_landmarks.landmark[16]  # Ring finger tip
    pinky_tip = hand_landmarks.landmark[20]  # Pinky finger tip
    thumb_tip = hand_landmarks.landmark[4]  # Thumb tip

    index_base = hand_landmarks.landmark[5]  # Index finger base
    thumb_base = hand_landmarks.landmark[2]  # Thumb base

    # Calculate Palm Center
    palm_x = (hand_landmarks.landmark[0].x + hand_landmarks.landmark[9].x) / 2  # Wrist + Middle Palm

    # Volume Up (Index Finger Up)
    if index_tip.y < hand_landmarks.landmark[6].y:
        return "Volume Up", palm_x

    # Volume Down (Index Finger Down)
    elif index_tip.y > hand_landmarks.landmark[6].y:
        return "Volume Down", palm_x

    # Move Hand Right -> Next Tab
    elif prev_palm_x is not None and palm_x - prev_palm_x > MOVEMENT_THRESHOLD:
        print("Detected: Move Right -> Next Tab")  # Debug print
        return "Next Tab", palm_x

    # Move Hand Left -> Previous Tab
    elif prev_palm_x is not None and prev_palm_x - palm_x > MOVEMENT_THRESHOLD:
        print("Detected: Move Left -> Previous Tab")  # Debug print
        return "Previous Tab", palm_x

    # Stop Detection (All Fingers Folded in Fist)
    elif (
        index_tip.y > index_base.y and
        middle_tip.y > index_base.y and
        ring_tip.y > index_base.y and
        pinky_tip.y > index_base.y and
        thumb_tip.y < thumb_base.y
    ):
        return "Stop", palm_x

    return "Unknown", palm_x

def perform_gesture_action(gesture):
    """Executes actions based on recognized gestures."""
    if gesture == "Volume Up":
        pyautogui.press("volumeup")
    elif gesture == "Volume Down":
        pyautogui.press("volumedown")
    elif gesture == "Next Tab":
        pyautogui.hotkey("ctrl", "tab")  # Switch to next tab
    elif gesture == "Previous Tab":
        pyautogui.hotkey("ctrl", "shift", "tab")  # Switch to previous tab

def start_gesture_detection():
    """Starts real-time gesture detection using webcam."""
    cap = cv2.VideoCapture(0)
    prev_palm_x = None  # Store previous palm position
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)  # Flip frame for natural control
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb_frame)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                gesture, palm_x = detect_gesture(hand_landmarks, prev_palm_x)

                if gesture == "Stop":
                    print("Stopping Gesture Detection...")
                    cap.release()
                    cv2.destroyAllWindows()
                    return  # Exit function to stop program

                perform_gesture_action(gesture)
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                # Update palm position for next frame
                prev_palm_x = palm_x

        cv2.imshow("Gesture Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):  # Press 'q' to quit
            break

    cap.release()
    cv2.destroyAllWindows()

# if __name__ == "__main__":
    # start_gesture_detection()