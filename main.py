import cv2
import mediapipe as mp
import pyautogui
import speech_recognition as sr
import threading
import time
import math

# --- Initialize Modules ---
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

# --- Global Variables ---
prev_y = 0
gesture_cooldown = 0
last_gesture_time = 0
COOLDOWN_TIME = 0.5  # seconds between gestures

# --- Helper Functions ---
def calculate_distance(p1, p2):
    """Calculate Euclidean distance between two points"""
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def count_fingers(hand_landmarks, w, h):
    """Count raised fingers"""
    finger_tips = [4, 8, 12, 16, 20]  # Thumb, Index, Middle, Ring, Pinky
    finger_pips = [3, 6, 10, 14, 18]
    
    fingers_up = 0
    landmarks = hand_landmarks.landmark
    
    # Thumb (special case - check horizontal distance)
    thumb_tip = landmarks[finger_tips[0]]
    thumb_pip = landmarks[finger_pips[0]]
    if thumb_tip.x < thumb_pip.x:  # For right hand
        fingers_up += 1
    
    # Other fingers (check vertical position)
    for i in range(1, 5):
        tip = landmarks[finger_tips[i]]
        pip = landmarks[finger_pips[i]]
        if tip.y < pip.y:
            fingers_up += 1
    
    return fingers_up

def detect_gesture(hand_landmarks, w, h):
    """Detect various hand gestures"""
    landmarks = hand_landmarks.landmark
    
    # Get key landmarks
    thumb_tip = landmarks[4]
    index_tip = landmarks[8]
    middle_tip = landmarks[12]
    ring_tip = landmarks[16]
    pinky_tip = landmarks[20]
    wrist = landmarks[0]
    
    # Convert to pixel coordinates
    thumb_pos = (int(thumb_tip.x * w), int(thumb_tip.y * h))
    index_pos = (int(index_tip.x * w), int(index_tip.y * h))
    middle_pos = (int(middle_tip.x * w), int(middle_tip.y * h))
    
    # Count fingers
    fingers = count_fingers(hand_landmarks, w, h)
    
    # Gesture 1: Fist (0 fingers) - Stop/Pause
    if fingers == 0:
        return "PAUSE", None
    
    # Gesture 2: One finger (Index) - Next slide
    elif fingers == 1 and index_tip.y < landmarks[6].y:
        return "NEXT", None
    
    # Gesture 3: Two fingers (Peace sign) - Previous slide
    elif fingers == 2:
        return "PREVIOUS", None
    
    # Gesture 4: Five fingers (Open palm) - Start presentation
    elif fingers == 5:
        return "START", None
    
    # Gesture 5: Pinch (Thumb + Index close) - Zoom
    distance = calculate_distance(thumb_pos, index_pos)
    if distance < 40:
        return "ZOOM", distance
    
    # Gesture 6: Three fingers - Reset/Home
    elif fingers == 3:
        return "HOME", None
    
    # Gesture 7: Four fingers - End presentation
    elif fingers == 4:
        return "END", None
    
    return None, None

def execute_gesture(gesture, param=None):
    """Execute the detected gesture"""
    global last_gesture_time
    
    current_time = time.time()
    if current_time - last_gesture_time < COOLDOWN_TIME:
        return False
    
    if gesture == "NEXT":
        pyautogui.press("right")
        last_gesture_time = current_time
        return True
    
    elif gesture == "PREVIOUS":
        pyautogui.press("left")
        last_gesture_time = current_time
        return True
    
    elif gesture == "START":
        pyautogui.press("f5")
        last_gesture_time = current_time
        return True
    
    elif gesture == "PAUSE":
        pyautogui.press("space")
        last_gesture_time = current_time
        return True
    
    elif gesture == "END":
        pyautogui.press("esc")
        last_gesture_time = current_time
        return True
    
    elif gesture == "HOME":
        pyautogui.press("home")
        last_gesture_time = current_time
        return True
    
    elif gesture == "ZOOM":
        # Zoom functionality can be customized
        pyautogui.hotkey("ctrl", "+")
        time.sleep(0.1)
        return False
    
    return False

# --- Voice Control Function ---
def voice_commands():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Voice Control Active — Say a command!")
        r.adjust_for_ambient_noise(source, duration=1)
        
        while True:
            try:
                audio = r.listen(source, timeout=3, phrase_time_limit=3)
                command = r.recognize_google(audio).lower()
                print(f"🎤 Command: {command}")

                # Navigation commands
                if "next" in command or "forward" in command:
                    pyautogui.press("right")
                    print("➡️ Next slide")
                    
                elif "previous" in command or "back" in command:
                    pyautogui.press("left")
                    print("⬅️ Previous slide")
                    
                elif "start" in command or "begin" in command or "present" in command:
                    pyautogui.press("f5")
                    print("▶️ Starting presentation")
                    
                elif "stop" in command or "exit" in command or "end" in command:
                    pyautogui.press("esc")
                    print("⏹️ Stopping presentation")
                    
                # Zoom commands
                elif "zoom in" in command or "increase" in command:
                    pyautogui.hotkey("ctrl", "+")
                    print("🔍 Zooming in")
                    
                elif "zoom out" in command or "decrease" in command:
                    pyautogui.hotkey("ctrl", "-")
                    print("🔍 Zooming out")
                    
                elif "reset zoom" in command or "actual size" in command:
                    pyautogui.hotkey("ctrl", "0")
                    print("🔍 Reset zoom")
                    
                # Scroll commands
                elif "scroll down" in command or "page down" in command:
                    pyautogui.scroll(-300)
                    print("⬇️ Scrolling down")
                    
                elif "scroll up" in command or "page up" in command:
                    pyautogui.scroll(300)
                    print("⬆️ Scrolling up")
                    
                # Additional commands
                elif "pause" in command or "space" in command:
                    pyautogui.press("space")
                    print("⏸️ Pause/Resume")
                    
                elif "home" in command or "first" in command:
                    pyautogui.press("home")
                    print("🏠 Going to first slide")
                    
                elif "last" in command or "final" in command:
                    pyautogui.press("end")
                    print("🏁 Going to last slide")
                    
                elif "full screen" in command:
                    pyautogui.press("f11")
                    print("🖥️ Toggling full screen")

            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                continue
            except Exception as e:
                print(f"⚠️ Voice error: {e}")
                continue

# --- Start Voice Thread ---
voice_thread = threading.Thread(target=voice_commands, daemon=True)
voice_thread.start()

print("\n" + "="*60)
print("🎮 ADVANCED PRESENTATION CONTROLLER")
print("="*60)
print("\n📋 HAND GESTURES:")
print("  👉 1 Finger (Index)    → Next Slide")
print("  ✌️  2 Fingers (Peace)   → Previous Slide")
print("  🖐️  5 Fingers (Open)    → Start Presentation (F5)")
print("  ✊ Fist (Closed)       → Pause/Play (Space)")
print("  🤟 3 Fingers           → Home/First Slide")
print("  🖖 4 Fingers           → End Presentation (ESC)")
print("  🤏 Pinch (Thumb+Index) → Zoom In")
print("  🤚 Palm Up/Down        → Scroll (Move hand vertically)")
print("\n🎤 VOICE COMMANDS:")
print("  'Next' / 'Forward' / 'Previous' / 'Back'")
print("  'Start' / 'Begin' / 'Present'")
print("  'Stop' / 'Exit' / 'End'")
print("  'Zoom in' / 'Zoom out' / 'Reset zoom'")
print("  'Scroll up' / 'Scroll down'")
print("  'Pause' / 'Home' / 'Last' / 'Full screen'")
print("\n⌨️  Press ESC to quit")
print("="*60 + "\n")

# --- Main Loop ---
while True:
    success, img = cap.read()
    if not success:
        print("❌ Failed to capture frame")
        break

    img = cv2.flip(img, 1)  # Mirror the image
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    h, w, _ = img.shape
    current_gesture = None
    
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Draw hand landmarks
            mp_draw.draw_landmarks(
                img, 
                hand_landmarks, 
                mp_hands.HAND_CONNECTIONS,
                mp_draw.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2),
                mp_draw.DrawingSpec(color=(255, 0, 0), thickness=2)
            )

            # Calculate hand center
            cx, cy = 0, 0
            for lm in hand_landmarks.landmark:
                cx += int(lm.x * w)
                cy += int(lm.y * h)
            cx //= 21
            cy //= 21
            
            # Draw center point
            cv2.circle(img, (cx, cy), 10, (255, 255, 0), -1)
            
            # Detect and execute gesture
            gesture, param = detect_gesture(hand_landmarks, w, h)
            if gesture:
                current_gesture = gesture
                execute_gesture(gesture, param)
            
            # Scroll detection (smooth scrolling based on hand movement)
            if prev_y != 0:
                delta_y = cy - prev_y
                if abs(delta_y) > 50:  # Threshold for scroll
                    if delta_y < 0:  # Hand moved up
                        pyautogui.scroll(150)
                        cv2.putText(img, "↑ SCROLL UP", (20, 50), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)
                    else:  # Hand moved down
                        pyautogui.scroll(-150)
                        cv2.putText(img, "↓ SCROLL DOWN", (20, 50), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
            
            prev_y = cy

    # Display current gesture
    if current_gesture:
        cv2.putText(img, f"Gesture: {current_gesture}", (20, h - 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
    
    # Display instructions
    cv2.putText(img, "ESC to quit | Show hand gestures", (20, 30),
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    cv2.imshow("🖐️ Hand + Voice Presentation Controller", img)
    
    if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
        print("\n👋 Exiting controller...")
        break

cap.release()
cv2.destroyAllWindows()
print("✅ Controller closed successfully")