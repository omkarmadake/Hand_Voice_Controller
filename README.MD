# 🎮 Advanced Presentation Controller

**Created by: Omkar Madake**

A powerful hands-free presentation control system that combines hand gesture recognition and voice commands to control your presentations seamlessly. Perfect for professional presentations, lectures, and remote teaching.

---

## ✨ Features

### 🖐️ Hand Gesture Control
- **Real-time hand tracking** using MediaPipe
- **7 intuitive gestures** for complete presentation control
- **Smooth scrolling** with vertical hand movements
- **Visual feedback** with on-screen gesture display

### 🎤 Voice Command Control
- **Natural language processing** for voice commands
- **Multi-threaded** - works simultaneously with gestures
- **Comprehensive command set** for all presentation needs
- **Background listening** with automatic noise adjustment

---

## 📋 Gesture Controls

| Gesture | Action | Description |
|---------|--------|-------------|
| 👉 **1 Finger** (Index) | Next Slide | Move to the next slide |
| ✌️ **2 Fingers** (Peace) | Previous Slide | Go back to previous slide |
| 🖐️ **5 Fingers** (Open Palm) | Start Presentation | Launch presentation (F5) |
| ✊ **Fist** (Closed) | Pause/Play | Toggle pause (Space) |
| 🤟 **3 Fingers** | Home | Jump to first slide |
| 🖖 **4 Fingers** | End Presentation | Exit presentation (ESC) |
| 🤏 **Pinch** (Thumb+Index) | Zoom In | Zoom into content |
| 🤚 **Palm Movement** | Scroll | Move hand up/down to scroll |

---

## 🎤 Voice Commands

### Navigation
- **"Next"** / **"Forward"** → Next slide
- **"Previous"** / **"Back"** → Previous slide
- **"Home"** / **"First"** → First slide
- **"Last"** / **"Final"** → Last slide

### Presentation Control
- **"Start"** / **"Begin"** / **"Present"** → Start presentation
- **"Stop"** / **"Exit"** / **"End"** → End presentation
- **"Pause"** / **"Space"** → Pause/Resume
- **"Full screen"** → Toggle full screen

### Zoom & Scroll
- **"Zoom in"** / **"Increase"** → Zoom in
- **"Zoom out"** / **"Decrease"** → Zoom out
- **"Reset zoom"** / **"Actual size"** → Reset zoom
- **"Scroll up"** / **"Page up"** → Scroll up
- **"Scroll down"** / **"Page down"** → Scroll down

---

## 🔧 Installation

### Prerequisites
- Python 3.7 or higher
- Webcam
- Microphone
- Windows/Mac/Linux

### Required Libraries

```bash
pip install opencv-python mediapipe pyautogui speechrecognition pyaudio
```

### Additional Setup

#### For Windows:
```bash
pip install pipwin
pipwin install pyaudio
```

#### For Mac:
```bash
brew install portaudio
pip install pyaudio
```

#### For Linux:
```bash
sudo apt-get install python3-pyaudio
```

---

## 🚀 Usage

1. **Clone or download** the script
2. **Install dependencies** (see Installation section)
3. **Run the script:**
   ```bash
   python presentation_controller.py
   ```
4. **Position yourself** in front of the webcam
5. **Show hand gestures** or **speak voice commands**
6. **Press ESC** to quit

---

## ⚙️ Configuration

### Adjust Detection Sensitivity
```python
# In the code, modify these parameters:
hands = mp_hands.Hands(
    min_detection_confidence=0.7,  # Increase for stricter detection
    min_tracking_confidence=0.7     # Increase for smoother tracking
)
```

### Modify Gesture Cooldown
```python
COOLDOWN_TIME = 0.5  # Seconds between gesture recognition
```

### Change Scroll Sensitivity
```python
if abs(delta_y) > 50:  # Lower value = more sensitive
    pyautogui.scroll(150)  # Adjust scroll speed
```

---

## 🎯 Use Cases

- 📊 **Business Presentations** - Control slides hands-free
- 🏫 **Teaching & Lectures** - Focus on content, not controls
- 🎥 **Live Streaming** - Seamless content navigation
- 🏥 **Medical Presentations** - Maintain sterile environment
- 🎨 **Art & Design Reviews** - Natural gesture interaction

---

## 🔍 Troubleshooting

### Webcam Issues
- Ensure no other application is using the webcam
- Try changing camera index: `cv2.VideoCapture(0)` → `cv2.VideoCapture(1)`

### Microphone Issues
- Check microphone permissions
- Test microphone in system settings
- Ensure PyAudio is correctly installed

### Gesture Recognition Issues
- Ensure good lighting
- Keep hand clearly visible
- Maintain distance of 1-2 feet from camera
- Make gestures slowly and deliberately

### Voice Recognition Issues
- Speak clearly and at moderate pace
- Reduce background noise
- Check internet connection (Google Speech Recognition requires internet)

---

## 🛠️ Technical Details

- **Hand Detection:** MediaPipe Hands (Google)
- **Voice Recognition:** Google Speech Recognition API
- **Automation:** PyAutoGUI for keyboard controls
- **Computer Vision:** OpenCV
- **Threading:** Multi-threaded for simultaneous gesture and voice control

---

## 📝 Notes

- The system requires an **internet connection** for voice recognition
- Gesture cooldown prevents accidental repeated commands
- The camera feed is **mirrored** for intuitive control
- All processing is done **locally** except voice recognition

---

## 🤝 Contributing

Feel free to fork this project and submit pull requests for:
- New gesture patterns
- Additional voice commands
- Performance improvements
- Bug fixes
- Documentation enhancements

---

## 📄 License

This project is open source and available for personal and educational use.

---

## 👨‍💻 Author

**Omkar Madake**

---

## 🙏 Acknowledgments

- MediaPipe by Google
- OpenCV Community
- SpeechRecognition Library
- PyAutoGUI Team

---

## 📞 Support

For issues, questions, or suggestions, please create an issue in the repository or contact the author.

---

**Made with ❤️ by Omkar Madake**