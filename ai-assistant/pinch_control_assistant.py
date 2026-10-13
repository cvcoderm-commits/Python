"""
Pinch Control AI Assistant
- Single quick pinch: right click
- Double quick pinch (two pinches close together): left click

Adjust APP_COMMAND for your OS below.
"""

import time
import platform
import subprocess
import math
from collections import deque
import threading

import cv2
import mediapipe as mp
import pyautogui
import pyttsx3
import speech_recognition as sr

# ---------- USER CONFIG ----------
# Which app to open on double-pinch. Update for your OS.
SYSTEM = platform.system()
if SYSTEM == "Darwin":  # macOS
    APP_COMMAND = ["open", "-a", "Calculator"]  # example: Calculator
elif SYSTEM == "Windows":
    # For Windows, you can use os.startfile or "start" via shell
    # Example: open Calculator on Win10/11 using "start" (requires shell=True)
    APP_COMMAND = ["calc.exe"]
else:  # Linux
    # Example: gnome-calculator; change to match your system
    APP_COMMAND = ["gnome-calculator"]

# Test phrase to speak when opening the app
TEST_PHRASE = "Opening your app now."

# Gesture thresholds
PINCH_DIST_THRESHOLD = 0.05  # normalized distance threshold for pinch (tune if needed)
HOLD_TIME = 0.7              # seconds: pinch held longer than this => "hold" (right click)
DOUBLE_PINCH_WINDOW = 0.6    # seconds within which two pinches constitute "double pinch"
DEBOUNCE_TIME = 0.25         # seconds to ignore repeated detection noise

# Blink detection threshold
EAR_THRESHOLD = 0.22

# ---------- END CONFIG ----------

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_face = mp.solutions.face_mesh

# Left and right eye landmark indices for EAR calculation
LEFT_EYE_IDX = [33, 160, 158, 133, 153, 144]
RIGHT_EYE_IDX = [362, 385, 387, 263, 373, 380]

# Text-to-speech engine
tts = pyttsx3.init()
tts.setProperty("rate", 160)

# For robust event timing
last_pinch_time = 0.0
pinch_start_time = None
pinch_ongoing = False
last_action_time = 0.0

# track when pinches happened for double-pinch detection
pinch_times = deque(maxlen=4)

# utility: open app depending on platform
def open_app():
    try:
        if SYSTEM == "Windows":
            # start the app (calc.exe etc.)
            subprocess.Popen(APP_COMMAND, shell=False)
        else:
            subprocess.Popen(APP_COMMAND)
        # speak test phrase
        tts.say(TEST_PHRASE)
        tts.runAndWait()
    except Exception as e:
        print("Failed to open app:", e)

# utility: normalized euclidean distance between two landmarks
def norm_dist(lm1, lm2):
    return math.hypot(lm1.x - lm2.x, lm1.y - lm2.y)

def eye_aspect_ratio(landmarks, eye_indices):
    # Compute EAR for one eye given landmark list and indices
    p1 = landmarks[eye_indices[0]]
    p2 = landmarks[eye_indices[1]]
    p3 = landmarks[eye_indices[2]]
    p4 = landmarks[eye_indices[3]]
    p5 = landmarks[eye_indices[4]]
    p6 = landmarks[eye_indices[5]]

    # vertical distances
    A = math.hypot(p2.x - p6.x, p2.y - p6.y)
    B = math.hypot(p3.x - p5.x, p3.y - p5.y)
    # horizontal distance
    C = math.hypot(p1.x - p4.x, p1.y - p4.y)

    ear = (A + B) / (2.0 * C) if C != 0 else 0
    return ear

def listen_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for command...")
        audio = recognizer.listen(source, phrase_time_limit=5)
    try:
        query = recognizer.recognize_google(audio)
        print(f"Recognized command: {query}")
        query_lower = query.lower()
        if "hey jarvis" in query_lower:
            # Remove "hey jarvis" from the command and strip whitespace
            command = query_lower.replace("hey jarvis", "").strip()
            return command
        else:
            return ""
    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return ""

def handle_command(query):
    if "time" in query:
        current_time = time.strftime("%I:%M %p")
        response = f"The current time is {current_time}"
        print(response)
        tts.say(response)
        tts.runAndWait()
    elif "open chrome" in query or "open google chrome" in query:
        response = "Opening Google Chrome"
        print(response)
        tts.say(response)
        tts.runAndWait()
        try:
            if SYSTEM == "Windows":
                subprocess.Popen(["start", "chrome"], shell=True)
            elif SYSTEM == "Darwin":
                subprocess.Popen(["open", "-a", "Google Chrome"])
            else:
                subprocess.Popen(["google-chrome"])
        except Exception as e:
            print("Failed to open Chrome:", e)
    elif "open calculator" in query:
        response = "Opening calculator"
        print(response)
        tts.say(response)
        tts.runAndWait()
        open_app()
    elif query.strip() == "":
        tts.say("I didn't catch that. Please try again.")
        tts.runAndWait()
    else:
        response = "Sorry, I don't understand that command."
        print(response)
        tts.say(response)
        tts.runAndWait()

def start_listening():
    query = listen_command()
    handle_command(query)

def main():
    global pinch_start_time, pinch_ongoing, last_pinch_time, last_action_time

    pending_single_pinch_time = None
    pending_position = None

    cap = cv2.VideoCapture(0)
    with mp_hands.Hands(
        max_num_hands=1,
        model_complexity=0,
        min_detection_confidence=0.6,
        min_tracking_confidence=0.6
    ) as hands, mp_face.FaceMesh(
        max_num_faces=1,
        refine_landmarks=True,
        min_detection_confidence=0.6,
        min_tracking_confidence=0.6
    ) as face_mesh:
        while True:
            now = time.time()

            # Check if there is a pending single pinch and if the DOUBLE_PINCH_WINDOW has passed
            if pending_single_pinch_time is not None:
                if now - pending_single_pinch_time > DOUBLE_PINCH_WINDOW:
                    # Trigger right click for single pinch
                    cx, cy = pending_position
                    print(f"[Action] Single pinch confirmed after delay -> right click at {cx},{cy}")
                    pyautogui.click(button="right")
                    pending_single_pinch_time = None
                    pending_position = None

            ret, frame = cap.read()
            if not ret:
                print("Couldn't read from camera. Exiting.")
                break

            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = hands.process(frame_rgb)
            face_results = face_mesh.process(frame_rgb)
            h, w, _ = frame.shape

            is_pinching = False
            pinch_distance_px = None

            blink_left = False
            blink_right = False

            if results.multi_hand_landmarks:
                hand = results.multi_hand_landmarks[0]
                # landmarks: thumb_tip is index 4, index_finger_tip is index 8
                thumb_tip = hand.landmark[4]
                index_tip = hand.landmark[8]
                dist_norm = norm_dist(thumb_tip, index_tip)
                pinch_distance_px = dist_norm * (w + h) / 2.0

                # decide pinch by normalized dist threshold
                if dist_norm < PINCH_DIST_THRESHOLD:
                    is_pinching = True

                # draw landmarks + pinch indicator
                mp_drawing.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)
                cx = int((1 - (thumb_tip.x + index_tip.x)/2) * w)
                cy = int((thumb_tip.y + index_tip.y)/2 * h)
                pyautogui.moveTo(cx, cy, duration=0.05)
                cv2.circle(frame, (cx, cy), 8, (0, 255, 0) if is_pinching else (0, 0, 255), -1)
                cv2.putText(frame, f"d={dist_norm:.3f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)

            # Blink detection
            if face_results.multi_face_landmarks:
                face_landmarks = face_results.multi_face_landmarks[0].landmark
                left_ear = eye_aspect_ratio(face_landmarks, LEFT_EYE_IDX)
                right_ear = eye_aspect_ratio(face_landmarks, RIGHT_EYE_IDX)

                if left_ear < EAR_THRESHOLD:
                    blink_left = True
                if right_ear < EAR_THRESHOLD:
                    blink_right = True

                # Draw EAR values on screen
                cv2.putText(frame, f"Left EAR: {left_ear:.2f}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,255), 1)
                cv2.putText(frame, f"Right EAR: {right_ear:.2f}", (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,255), 1)

            # Trigger clicks on blinks
            if blink_left and blink_right:
                cx, cy = pyautogui.position()
                print(f"[Action] Both eyes blink detected -> listening for command at {cx},{cy}")
                tts.say("Listening, say Hey Jarvis followed by your command.")
                tts.runAndWait()
                threading.Thread(target=start_listening).start()
                time.sleep(0.5)  # debounce delay to avoid multiple triggers

            elif blink_left:
                cx, cy = pyautogui.position()
                print(f"[Action] Left eye blink detected -> left click at {cx},{cy}")
                pyautogui.click(button="left")
                cv2.putText(frame, "Left Eye Blink -> Left Click", (10, h-50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
                time.sleep(0.3)  # debounce delay to avoid multiple clicks

            elif blink_right:
                cx, cy = pyautogui.position()
                print(f"[Action] Right eye blink detected -> right click at {cx},{cy}")
                pyautogui.click(button="right")
                cv2.putText(frame, "Right Eye Blink -> Right Click", (10, h-70), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)
                time.sleep(0.3)  # debounce delay to avoid multiple clicks

            # state machine for pinch detection -> actions
            if is_pinching:
                if not pinch_ongoing:
                    # pinch just started
                    pinch_ongoing = True
                    pinch_start_time = now
                # else: pinch continues
            else:
                if pinch_ongoing:
                    # pinch just ended -> calculate duration
                    pinch_ongoing = False
                    pinch_duration = now - (pinch_start_time or now)
                    pinch_times.append(now)

                    # filter out if too close to last action (debounce)
                    if now - last_action_time < DEBOUNCE_TIME:
                        # ignore this event as bounce/noise
                        pass
                    else:
                        # Check double-pinch: if previous pinch happened within DOUBLE_PINCH_WINDOW
                        if len(pinch_times) >= 2 and (pinch_times[-1] - pinch_times[-2]) <= DOUBLE_PINCH_WINDOW:
                            # double pinch detected -> left click
                            last_action_time = now
                            # Cancel pending single pinch if any
                            pending_single_pinch_time = None
                            pending_position = None
                            cx, cy = pyautogui.position()
                            print(f"[Action] Double pinch detected -> left click at {cx},{cy}")
                            pyautogui.click(button="left")
                            cv2.putText(frame, "Double Pinch -> Left Click", (10, h-20), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
                        else:
                            # Instead of immediate single pinch action, set pending single pinch
                            pending_single_pinch_time = now
                            pending_position = pyautogui.position()

            # Show helpful hints on screensw3sseseeszse4xddx4c4dx;;][[]zs[]3s[sw\rr\]re'ee=e=2p[epe3=e3]r]]]]]]r]r]r]eeeee[e[e]e]w[aZzA{[wewpw2[p;w;f]]}]]
            cv2.rectangle(frame, (0, h-90), (w, h), (0,0,0), -1)
            cv2.putText(frame, "Gestures: 1 pinch = right click | 2 pinches = left click", (10, h-65),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200,200,200), 1)
            cv2.putText(frame, "Blink Left Eye = Left Click | Blink Right Eye = Right Click", (10, h-45),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200,200,200), 1)

            cv2.imshow("Pinch Assistant", frame)
            key = cv2.waitKey(1) & 0xFF
            if key == 27:  # ESC
                break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()