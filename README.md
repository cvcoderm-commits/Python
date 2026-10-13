# Python Projects

Python projects by Mahir Patel: management systems, AI assistants, console games and turtle graphics.

## 🗂️ Projects (`projects/`)

| Project | What it does | Needs |
|---|---|---|
| `bank_management_system.py` | Open accounts, deposit, withdraw, check balance | MySQL |
| `library_management.py` | Add, issue and return books | MySQL |
| `expense_manager.py` | Track income and expenses | MySQL |
| `tours_and_travel.py` | Book and manage travel packages | MySQL |
| `contact_management_system.py` | Desktop contact book with a GUI | Tkinter + SQLite |
| `medical_store.py` | Medicine stock and billing | — |
| `parking_lot.py` | Two- and four-wheeler parking slots | — |
| `electricity_bill.py` | Calculates electricity bills | — |
| `resort_management.py` | Resort guest records | — |
| `chatbot.py` | College help-desk chatbot | — |
| `password_generator.py` | Random secure passwords | — |

### MySQL projects

Create the database the script uses, then set your MySQL password as an environment variable before running:

```bash
export MYSQL_PASSWORD="your-password"
python3 projects/bank_management_system.py
```

## 🤖 AI assistants (`ai-assistant/`)

- `jarvis_assistant.py` is a voice assistant with hand tracking, web search, weather and app control. It reads its keys from environment variables (`GOOGLE_API_KEY`, `GOOGLE_CSE_ID`, `OPENWEATHER_API_KEY`), which you can put in a `.env` file.
- `pinch_control_assistant.py` controls the mouse with hand pinches through the webcam.

Install what they need:

```bash
pip install opencv-python mediapipe pyautogui pyttsx3 SpeechRecognition pynput requests python-dotenv
```

## 🎮 Console games (`console-games/`)

GK quiz, maths quiz, mood test, snake and ladder, tic-tac-toe, rock-paper-scissors, number guessing, coin toss, a mini payment app and pattern printing.

## 🐢 Turtle graphics (`turtle-graphics/`)

Drawings made with Python's `turtle` module, including a panda and a star.

## 🎲 Ludo (`Ludo-Game-in-Python-master/`)

A command-line Ludo game.

## Running

```bash
python3 console-games/tic_tac_toe.py
```
