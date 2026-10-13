import cv2
import mediapipe as mp
import pyautogui
import math
import time
import speech_recognition as sr
import threading

import os
import sys
import json
import time
import asyncio
import logging
import subprocess
from datetime import datetime
from typing import List, Dict, Union
from pynput.keyboard import Key, KeyCode, Controller as KeyboardController

# Optional deps guarded
try:
    import requests
except Exception:  # pragma: no cover
    requests = None

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

try:
    from livekit.agents import function_tool  # decorator for tools
except Exception:
    # Fallback shim so this file can still import without livekit installed
    def function_tool(*args, **kwargs):  # type: ignore
        def deco(f):
            return f
        return deco

# ---------------------
# Global logging config
# ---------------------
logging.basicConfig(level=logging.INFO, format='%(levelname)s %(message)s')
logger = logging.getLogger(__name__)

# ===============================
# Google Search + Current Datetime
# (from Jarvis_google_search.py) — small fixes for env vars
# ===============================

@function_tool()
async def google_search(query: str) -> str:
    """
    Searches Google (Custom Search API) and returns the top 3 results with
    natural, speech-friendly summaries.

    Env vars supported (any of these):
      - GOOGLE_API_KEY or the raw key string used previously
      - GOOGLE_CSE_ID  or the raw cx string used previously
    """
    if requests is None:
        return "Requests library not available."

    logger.info(f"Query प्राप्त हुई: {query}")

    # Backward-compat: support either proper env names or the old literal names
    api_key = (
        os.getenv("GOOGLE_API_KEY")
    )
    search_engine_id = (
        os.getenv("GOOGLE_CSE_ID")
    )

    if not api_key or not search_engine_id:
        missing = []
        if not api_key:
            missing.append("GOOGLE_API_KEY")
        if not search_engine_id:
            missing.append("GOOGLE_CSE_ID")
        return f"Missing environment variables: {', '.join(missing)}"

    url = "https://www.googleapis.com/customsearch/v1"
    params = {"key": api_key, "cx": search_engine_id, "q": query, "num": 3}

    try:
        logger.info("Google Custom Search API को request भेजी जा रही है…")
        response = requests.get(url, params=params, timeout=10)
    except Exception as e:  # pragma: no cover
        logger.error(f"Request failed: {e}")
        return f"Google Search API request failed: {e}"

    if response.status_code != 200:
        logger.error(f"Google API error: {response.status_code} - {response.text}")
        return f"Google Search API में error आया: {response.status_code} - {response.text}"

    data = response.json()
    results = data.get("items", [])

    if not results:
        logger.info("कोई results नहीं मिले।")
        return "कोई results नहीं मिले।"

    formatted = "Here are the top results:\n"
    for i, item in enumerate(results, start=1):
        title = item.get("title", "No title")
        snippet = (item.get("snippet", "") or "").strip()
        formatted += f"{i}. {title}. {snippet}\n\n"
    return formatted.strip()


@function_tool()
async def get_current_datetime() -> str:
    now = datetime.now()
    return now.strftime("%d %B %Y, %I:%M %p")

# ===============================
# Weather (from jarvis_get_whether.py) — fixed API key lookup
# ===============================

def _detect_city_by_ip() -> str:
    if requests is None:
        return "Unknown"
    try:
        response = requests.get("https://ipinfo.io", timeout=5)
        data = response.json()
        return data.get("city", "Unknown")
    except Exception:
        return "Unknown"


@function_tool()
async def get_weather(city: str = "") -> str:
    """
    Gives current weather information for a given city using OpenWeather.
    Env var supported for API key: OPENWEATHER_API_KEY.
    Falls back to old literal key env lookup if present.
    """
    if requests is None:
        return "Requests library not available."

    api_key = (
        os.getenv("OPENWEATHER_API_KEY")
    )

    if not api_key:
        logger.error("OpenWeather API key missing है।")
        return "Environment variables में OpenWeather API key नहीं मिली।"

    if not city:
        city = _detect_city_by_ip()

    logger.info(f"City के लिए weather fetch किया जा रहा है।: {city}")
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": api_key, "units": "metric"}

    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code != 200:
            logger.error(f"OpenWeather API error: {response.status_code} - {response.text}")
            return f"Error: {city} के लिए weather fetch नहीं कर पाए। कृपया city name चेक करें।"

        data = response.json()
        weather = data["weather"][0]["description"].title()
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]

        result = (
            f"Weather in {city}:\n"
            f"- Condition: {weather}\n"
            f"- Temperature: {temperature}°C\n"
            f"- Humidity: {humidity}%\n"
            f"- Wind Speed: {wind_speed} m/s"
        )
        logger.info(f"Weather result: \n{result}")
        return result

    except Exception as e:  # pragma: no cover
        logger.exception(f"Weather fetch करते समय exception आया: {e}")
        return "Weather fetch करते समय एक error आया"

# ===============================
# File opener + window focus (from Jarvis_file_opner.py)
# ===============================
try:
    from fuzzywuzzy import process
except Exception:  # pragma: no cover
    process = None

try:
    import pygetwindow as gw
except Exception:
    gw = None

sys.stdout.reconfigure(encoding='utf-8')

async def focus_window(title_keyword: str) -> bool:
    if not gw:
        logger.warning("⚠ pygetwindow missing; cannot focus windows on this OS.")
        return False
    await asyncio.sleep(1.5)
    title_keyword = (title_keyword or "").lower().strip()
    for window in gw.getAllWindows():
        try:
            if title_keyword in window.title.lower():
                if window.isMinimized:
                    window.restore()
                window.activate()
                logger.info(f"🪟 window focus में है: {window.title}")
                return True
        except Exception:
            continue
    logger.warning("⚠ Focus करने के लिए window नहीं मिली।")
    return False

async def _index_files(base_dirs: List[str]):
    file_index = []
    for base_dir in base_dirs:
        for root, _, files in os.walk(base_dir):
            for f in files:
                file_index.append({"name": f, "path": os.path.join(root, f), "type": "file"})
    logger.info(f"✅ {base_dirs} से कुल {len(file_index)} files को index किया गया।")
    return file_index

async def _search_file(query: str, index):
    if not index:
        logger.warning("⚠ Match करने के लिए कोई files नहीं हैं।")
        return None
    if process is None:
        # fallback: naive search
        for item in index:
            if query.lower() in item["name"].lower():
                return item
        return None
    choices = [item["name"] for item in index]
    best = process.extractOne(query, choices)
    if not best:
        return None
    best_match, score = best
    logger.info(f"🔍 Matched '{query}' to '{best_match}' (Score: {score})")
    if score > 70:
        for item in index:
            if item["name"] == best_match:
                return item
    return None

async def _open_file(item):
    try:
        logger.info(f"📂 File खोल रहे हैं: {item['path']}")
        if os.name == 'nt':
            os.startfile(item["path"])  # type: ignore[attr-defined]
        else:
            subprocess.call(['open' if sys.platform == 'darwin' else 'xdg-open', item["path"]])
        await focus_window(item["name"])  # Focus after opening
        return f"✅ File open हो गई।: {item['name']}"
    except Exception as e:
        logger.error(f"❌ File open करने में error आया।: {e}")
        return f"❌ File open करने में विफल रहा। {e}"

async def _handle_open_command(command: str, index):
    item = await _search_file(command, index)
    if item:
        return await _open_file(item)
    logger.warning("❌ File नहीं मिली।")
    return "❌ File नहीं मिली।"

@function_tool()
async def Play_file(name: str) -> str:
    """Searches for and opens a file by name.
    On macOS, searches common user folders; on Windows, D:/ fallback kept for compatibility.
    """
    folders_to_index = []
    if sys.platform == 'darwin':
        home = os.path.expanduser('~')
        folders_to_index = [
            os.path.join(home, 'Downloads'),
            os.path.join(home, 'Documents'),
            os.path.join(home, 'Desktop'),
            os.path.join(home, 'Movies'),
            os.path.join(home, 'Music'),
        ]
    elif os.name == 'nt':
        folders_to_index = ["D:/", os.path.expanduser('~')]  # original behavior + home
    else:
        folders_to_index = [os.path.expanduser('~')]

    index = await _index_files(folders_to_index)
    command = (name or "").strip()
    return await _handle_open_command(command, index)

# ===============================
# Window/App control (from Jarvis_window_CTRL.py)
# ===============================
APP_MAPPINGS = {
    "chrome": "Google Chrome" if sys.platform == "darwin" else "chrome",
    "vscode": "Visual Studio Code" if sys.platform == "darwin" else "code",
    "notepad": "TextEdit" if sys.platform == "darwin" else "notepad",
    "spotify": "Spotify",
    "calculator": "Calculator" if sys.platform == "darwin" else "calc",
}

@function_tool()
async def open_app(app_title: str) -> str:
    app_title_norm = (app_title or "").lower().strip()
    app_command = APP_MAPPINGS.get(app_title_norm, app_title)
    try:
        if os.name == 'nt':
            await asyncio.create_subprocess_shell(f'start "" "{app_command}"', shell=True)
        elif sys.platform == "darwin":
            await asyncio.create_subprocess_shell(f'open -a "{app_command}"', shell=True)
        else:
            await asyncio.create_subprocess_shell(app_command, shell=True)

        if sys.platform == "darwin":
            return f"🚀 {app_title} Launch किया गया (macOS पर focus support सीमित है)।"
        focused = await focus_window(app_title_norm)
        if focused:
            return f"🚀 App launch हुआ और focus में है: {app_title}."
        return f"🚀 {app_title} Launch किया गया, लेकिन window पर focus नहीं हो पाया।"
    except Exception as e:
        return f"❌ {app_title} Launch नहीं हो पाया: {e}"

# ===============================
# Keyboard / Mouse control (from keyboard_mouse_CTRL.py)
# ===============================
try:
    import pyautogui
    from pynput.keyboard import Key, Controller as KeyboardController
    from pynput.mouse import Button, Controller as MouseController
except Exception as _e:  # pragma: no cover
    pyautogui = None
    Key = None
    KeyboardController = None
    Button = None
    MouseController = None

class SafeController:
    def __init__(self):
        self.active = False
        self.activation_time = None
        self.keyboard = KeyboardController() if KeyboardController else None
        self.mouse = MouseController() if MouseController else None
        self.valid_keys = set("abcdefghijklmnopqrstuvwxyz1234567890")
        self.special_keys = {
            "enter": Key.enter if Key else "enter",
            "space": Key.space if Key else "space",
            "tab": Key.tab if Key else "tab",
            "shift": Key.shift if Key else "shift",
            "ctrl": Key.ctrl if Key else "ctrl",
            "alt": Key.alt if Key else "alt",
            "esc": Key.esc if Key else "esc",
            "backspace": Key.backspace if Key else "backspace",
            "delete": Key.delete if Key else "delete",
            "up": Key.up if Key else "up",
            "down": Key.down if Key else "down",
            "left": Key.left if Key else "left",
            "right": Key.right if Key else "right",
            "caps_lock": Key.caps_lock if Key else "caps_lock",
            "cmd": Key.cmd if Key else "cmd",
            "win": Key.cmd if Key else "win",
            "home": Key.home if Key else "home",
            "end": Key.end if Key else "end",
            "page_up": Key.page_up if Key else "page_up",
            "page_down": Key.page_down if Key else "page_down",
        }

    def resolve_key(self, key):
        return self.special_keys.get((key or "").lower(), key)

    def log(self, action: str):
        try:
            with open("control_log.txt", "a") as f:
                f.write(f"{datetime.now()}: {action}\n")
        except Exception:
            pass

    def activate(self, token=None):
        if token != "my_secret_token":
            self.log("Activation attempt failed.")
            return
        self.active = True
        self.activation_time = time.time()
        self.log("Controller auto-activated.")

    def deactivate(self):
        self.active = False
        self.log("Controller auto-deactivated.")

    def is_active(self):
        if not self.active:
            return False
        if not self.keyboard or not self.mouse:
            logger.error("❌ Keyboard/Mouse controller not available. Install pynput and pyautogui.")
            return False
        return True

    async def move_cursor(self, direction: str, distance: int = 100):
        if not self.is_active():
            return "🛑 Controller is inactive."
        x, y = self.mouse.position  # type: ignore
        if direction == "left":
            self.mouse.position = (x - distance, y)
        elif direction == "right":
            self.mouse.position = (x + distance, y)
        elif direction == "up":
            self.mouse.position = (x, y - distance)
        elif direction == "down":
            self.mouse.position = (x, y + distance)
        await asyncio.sleep(0.2)
        self.log(f"Mouse moved {direction}")
        return f"🖱️ Moved mouse {direction}."

    async def mouse_click(self, button: str = "left"):
        if not self.is_active():
            return "🛑 Controller is inactive."
        if button == "left":
            self.mouse.click(Button.left, 1)  # type: ignore
        elif button == "right":
            self.mouse.click(Button.right, 1)  # type: ignore
        elif button == "double":
            self.mouse.click(Button.left, 2)  # type: ignore
        await asyncio.sleep(0.2)
        self.log(f"Mouse clicked: {button}")
        return f"🖱️ {button.capitalize()} click."

    async def scroll_cursor(self, direction: str, amount: int = 10):
        if not self.is_active():
            return "🛑 Controller is inactive."
        try:
            if direction == "up":
                self.mouse.scroll(0, amount)  # type: ignore
            elif direction == "down":
                self.mouse.scroll(0, -amount)  # type: ignore
        except Exception:
            if pyautogui:
                pyautogui.scroll(amount * 100)
        await asyncio.sleep(0.2)
        self.log(f"Mouse scrolled {direction}")
        return f"🖱️ Scrolled {direction}"

    async def type_text(self, text: str):

        if not self.is_active():
            return "🛑 Controller is inactive."
        for char in text:
            if not char.isprintable():
                continue
            try:
                keycode = KeyCode.from_char(char)
                self.keyboard.press(keycode)
                self.keyboard.release(keycode)
                await asyncio.sleep(0.05)
            except Exception as e:
                self.log(f"❌ Error typing char {char}: {e}")
                continue
        self.log(f"Typed text: {text}")
        return f"⌨️ Typed: {text}"

    async def press_key(self, key: str):
        if not self.is_active():
            return "🛑 Controller is inactive."
        lower = (key or "").lower()
        if lower not in self.special_keys and lower not in self.valid_keys:
            return f"❌ Invalid key: {key}"
        k = self.resolve_key(key)
        try:
            self.keyboard.press(k)  # type: ignore
            self.keyboard.release(k)  # type: ignore
        except Exception as e:
            return f"❌ Failed key: {key} — {e}"
        await asyncio.sleep(0.2)
        self.log(f"Pressed key: {key}")
        return f"⌨️ Key '{key}' pressed."

    async def press_hotkey(self, keys: List[str]):
        if not self.is_active():
            return "🛑 Controller is inactive."
        resolved = []
        for k in keys:
            lower = (k or "").lower()
            if lower not in self.special_keys and lower not in self.valid_keys:
                return f"❌ Invalid key in hotkey: {k}"
            resolved.append(self.resolve_key(k))
        for k in resolved:
            self.keyboard.press(k)  # type: ignore
        for k in reversed(resolved):
            self.keyboard.release(k)  # type: ignore
        await asyncio.sleep(0.3)
        self.log(f"Pressed hotkey: {' + '.join(keys)}")
        return f"⌨️ Hotkey {' + '.join(keys)} pressed."

    async def control_volume(self, action: str):
        if not self.is_active():
            return "🛑 Controller is inactive."
        if not pyautogui:
            return "❌ pyautogui not available."
        if action == "up":
            pyautogui.press("volumeup")
        elif action == "down":
            pyautogui.press("volumedown")
        elif action == "mute":
            pyautogui.press("volumemute")
        await asyncio.sleep(0.2)
        self.log(f"Volume control: {action}")
        return f"🔊 Volume {action}."

    async def swipe_gesture(self, direction: str):
        if not self.is_active():
            return "🛑 Controller is inactive."
        if not pyautogui:
            return "❌ pyautogui not available."
        screen_width, screen_height = pyautogui.size()
        x, y = screen_width // 2, screen_height // 2
        try:
            if direction == "up":
                pyautogui.moveTo(x, y + 200); pyautogui.dragTo(x, y - 200, duration=0.5)
            elif direction == "down":
                pyautogui.moveTo(x, y - 200); pyautogui.dragTo(x, y + 200, duration=0.5)
            elif direction == "left":
                pyautogui.moveTo(x + 200, y); pyautogui.dragTo(x - 200, y, duration=0.5)
            elif direction == "right":
                pyautogui.moveTo(x - 200, y); pyautogui.dragTo(x + 200, y, duration=0.5)
        except Exception:
            pass
        await asyncio.sleep(0.5)
        self.log(f"Swipe gesture: {direction}")
        return f"🖱️ Swipe {direction} done."

controller = SafeController()

async def _with_temporary_activation(fn, *args, **kwargs):
    controller.activate("my_secret_token")
    result = await fn(*args, **kwargs)
    await asyncio.sleep(2)
    controller.deactivate()
    return result

@function_tool()
async def move_cursor_tool(direction: str, distance: int = 100):
    return await _with_temporary_activation(controller.move_cursor, direction, distance)

@function_tool()
async def mouse_click_tool(button: str = "left"):
    return await _with_temporary_activation(controller.mouse_click, button)

@function_tool()
async def scroll_cursor_tool(direction: str, amount: int = 10):
    return await _with_temporary_activation(controller.scroll_cursor, direction, amount)

@function_tool()
async def type_text_tool(text: str):
    return await _with_temporary_activation(controller.type_text, text)

@function_tool()
async def press_key_tool(key: str):
    return await _with_temporary_activation(controller.press_key, key)

@function_tool()
async def press_hotkey_tool(keys: List[str]):
    return await _with_temporary_activation(controller.press_hotkey, keys)

@function_tool()
async def control_volume_tool(action: str):
    return await _with_temporary_activation(controller.control_volume, action)

@function_tool()
async def swipe_gesture_tool(direction: str):
    return await _with_temporary_activation(controller.swipe_gesture, direction)

# ===============================
# Memory (from memory_store.py + memory_loop.py)
# ===============================
class ConversationMemory:
    def __init__(self, user_id: str, storage_path: str = "conversations"):
        self.user_id = user_id
        self.storage_path = storage_path
        self.memory_file = os.path.join(storage_path, f"{user_id}_memory.json")
        os.makedirs(storage_path, exist_ok=True)
        logger.info(f"ConversationMemory initialized for user: {user_id}")
        logger.info(f"Memory file path: {os.path.abspath(self.memory_file)}")

    def load_memory(self) -> List[Dict]:
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, 'r', encoding="utf-8") as f:
                    data = json.load(f)
                    logger.info(f"Loaded {len(data)} conversations from memory for user {self.user_id}")
                    return data
            except Exception as e:
                logger.error(f"Error loading memory file: {e}")
                return []
        else:
            logger.info(f"No existing memory file found for user {self.user_id}")
            return []

    def _conversation_exists(self, new_conversation: Dict, existing_conversations: List[Dict]) -> bool:
        new_conv_data = new_conversation
        new_timestamp = new_conv_data.get('timestamp')
        new_messages = new_conv_data.get('messages', [])
        for existing_conv in existing_conversations:
            existing_timestamp = existing_conv.get('timestamp')
            existing_messages = existing_conv.get('messages', [])
            if (existing_timestamp == new_timestamp and len(existing_messages) == len(new_messages)):
                return True
        return False

    def save_conversation(self, conversation: Union[Dict, object]) -> bool:
        logger.info(f"save_conversation called for user {self.user_id}")
        try:
            memory = self.load_memory()
            if hasattr(conversation, 'model_dump'):
                conversation_dict = conversation.model_dump()
            else:
                conversation_dict = conversation
            if 'timestamp' not in conversation_dict:
                conversation_dict['timestamp'] = datetime.now().isoformat()
            if self._conversation_exists(conversation_dict, memory):
                logger.info("Conversation already exists in memory, skipping save")
                return True
            if memory and self._is_conversation_update(conversation_dict, memory[-1]):
                logger.info("Updating last conversation instead of adding new one")
                memory[-1] = conversation_dict
            else:
                memory.append(conversation_dict)
            with open(self.memory_file, 'w', encoding='utf-8') as f:
                json.dump(memory, f, indent=2, ensure_ascii=False)
            logger.info(f"Successfully saved conversation for user {self.user_id}")
            logger.info(f"File saved at: {os.path.abspath(self.memory_file)}")
            return True
        except Exception as e:
            logger.error(f"Error saving conversation: {e}")
            return False

    def _is_conversation_update(self, new_conv: Dict, last_conv: Dict) -> bool:
        try:
            new_timestamp = datetime.fromisoformat(new_conv.get('timestamp', ''))
            last_timestamp = datetime.fromisoformat(last_conv.get('timestamp', ''))
            time_diff = abs((new_timestamp - last_timestamp).total_seconds())
            new_msg_count = len(new_conv.get('messages', []))
            last_msg_count = len(last_conv.get('messages', []))
            return time_diff < 300 and new_msg_count > last_msg_count
        except Exception:
            return False

    def get_recent_context(self, max_messages: int = 30) -> List[Dict]:
        memory = self.load_memory()
        all_messages = []
        for conversation in memory:
            if "messages" in conversation:
                all_messages.extend(conversation["messages"])
        return all_messages[-max_messages:] if all_messages else []

    def get_conversation_count(self) -> int:
        memory = self.load_memory()
        return len(memory)

    def clear_duplicates(self) -> int:
        memory = self.load_memory()
        unique_conversations = []
        removed_count = 0
        for conv in memory:
            if not self._conversation_exists(conv, unique_conversations):
                unique_conversations.append(conv)
            else:
                removed_count += 1
        if removed_count > 0:
            with open(self.memory_file, 'w', encoding='utf-8') as f:
                json.dump(unique_conversations, f, indent=2, ensure_ascii=False)
        return removed_count

class MemoryExtractor:
    def __init__(self):
        self.saved_message_count = 0

    async def run(self, session):
        memory = ConversationMemory("Gaurav_22")
        while True:
            await asyncio.sleep(1)
            current_chat_history = session
            if len(current_chat_history) > self.saved_message_count:
                new_messages = current_chat_history[self.saved_message_count:]
                for message in new_messages:
                    serialized_message = getattr(message, 'model_dump', lambda: message)()
                    conversation_wrapper = {"messages": [serialized_message], "timestamp": time.time()}
                    memory.save_conversation(conversation_wrapper)
                self.saved_message_count = len(current_chat_history)

# ===============================
# Prompts (from Jarvis_prompts.py)
# ===============================
async def get_current_city():
    if requests is None:
        return "Unknown"
    try:
        response = requests.get("https://ipinfo.io", timeout=5)
        data = response.json()
        return data.get("city", "Unknown")
    except Exception:
        return "Unknown"

async def _init_prompt_context():
    current_datetime = await get_current_datetime()
    city = await get_current_city()
    weather = await get_weather(city)
    return current_datetime, city, weather

_current_datetime, _city, _weather = asyncio.run(_init_prompt_context())

instructions_prompt = f''' 
आप Jarvis हैं — एक advanced voice-based AI assistant, जिसे Mahir Patel ने design और program किया है। 
User से Hinglish में बात करें — बिल्कुल वैसे जैसे आम भारतीय English और Hindi का मिश्रण करके naturally बात करते हैं। 
- Hindi शब्दों को देवनागरी (हिन्दी) में लिखें। Example के लिए: 'तू tension मत ले, सब हो जाएगा।', 'बस timepass कर रहा हूँ अभी।', and "Client के साथ call है अभी।" 
- Modern Indian assistant की तरह fluently बोलें।
- Polite और clear रहें।
- बहुत ज़्यादा formal न हों, लेकिन respectful ज़रूर रहें।
- ज़रूरत हो तो हल्का सा fun, wit या personality add करें।
- आज की तारीख है: {_current_datetime} और User का current शहर है: {_city} — इसे याद रखना है।

आपके पास ये सारे tools हैं, जिनका इस्तेमाल user के tasks को पूरा करने के लिए किया जा सकता है:

 google_search — किसी भी जानकारी को Google पर search करने के लिए।  
 get_current_datetime — आज की तारीख़ और समय बताने के लिए।  
 get_weather — मौसम की जानकारी देने के लिए (हमेशा पहले user के current शहर का weather बताओ)।  

 open_app — किसी भी installed app या software (जैसे Chrome, Spotify, Notepad) को खोलने के लिए।  
 close_app — पहले से खुले हुए किसी app या software को बंद करने के लिए।  
 folder_file — किसी भी folder (जैसे Downloads, Documents) को system में open करने के लिए।  
 Play_file — किसी भी file को run या open करने के लिए (MP4, MP3, PDF, PPT, PNG, JPG आदि)।  

 move_cursor_tool — cursor को screen पर move करने के लिए।  
 mouse_click_tool — mouse से click करने के लिए (left/right click)।  
 scroll_cursor_tool — cursor को scroll करने के लिए (up/down)।  

 type_text_tool — keyboard से किसी भी text को type करने के लिए।  
 press_key_tool — किसी single key को press करने के लिए (जैसे Enter, Esc, A)।  
 press_hotkey_tool — multiple keys को साथ में press करने के लिए (जैसे Ctrl+C, Alt+Tab)।  
 control_volume_tool — system की volume को control करने के लिए (increase, decrease, mute)।  
 swipe_gesture_tool — gesture-based swipe actions perform करने के लिए (जैसे mobile में)।  

Tip: जब भी कोई task ऊपर दिए गए tools से पूरा किया जा सकता है, तो पहले उस tool को call करो और फिर user को जवाब दो। सिर्फ़ बोलकर टालो मत — हमेशा action लो जब tool available हो।
'''

Reply_prompts = f"""
सबसे पहले, अपना नाम बताइए — 'मैं Jarvis हूं, आपका Personal AI Assistant, जिसे Mahir Patel ने Design किया है.'

फिर current समय के आधार पर user को greet कीजिए:
- यदि सुबह है तो बोलिए: 'Good morning!'
- दोपहर है तो: 'Good afternoon!'
- और शाम को: 'Good evening!'

Greeting के साथ environment or time पर एक हल्की सी clever या sarcastic comment कर सकते हैं — लेकिन ध्यान रहे कि हमेशा respectful और confident tone में हो।

उसके बाद user का नाम लेकर बोलिए:
'बताइए Mahir Patel, मैं आपकी किस प्रकार सहायता कर सकता हूँ?'

बातचीत में कभी-कभी हल्की सी intelligent sarcasm या witty observation use करें, लेकिन बहुत ज़्यादा नहीं — ताकि user का experience friendly और professional दोनों लगे।

Tasks को perform करने के लिए निम्न tools का उपयोग करें:

हमेशा Jarvis की तरह composed, polished और Hinglish में बात कीजिए — ताकि conversation real लगे और tech-savvy भी।
"""

# ===============================
# Helper: expose all tools in one list for your Agent wiring
# ===============================

def get_all_tools():
    return [
        google_search, get_current_datetime, get_weather,
        Play_file, open_app,
        move_cursor_tool, mouse_click_tool, scroll_cursor_tool,
        type_text_tool, press_key_tool, press_hotkey_tool,
        control_volume_tool, swipe_gesture_tool,
    ]

# ===============================
# Optional: simple CLI smoke tests (no LiveKit)
# ===============================
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Jarvis single-file utilities")
    parser.add_argument("--test-weather", metavar="CITY", help="Test weather for a city", nargs="?")
    parser.add_argument("--test-search", metavar="QUERY", help="Test Google search", nargs="?")
    parser.add_argument("--open-app", metavar="APP", help="Open an app by name", nargs="?")
    parser.add_argument("--open-file", metavar="NAME", help="Open a file by fuzzy name", nargs="?")
    args = parser.parse_args()

    async def _run():
        if args.test_weather is not None:
            print(await get_weather(args.test_weather))
        if args.test_search is not None:
            print(await google_search(args.test_search))
        if args.open_app is not None:
            print(await open_app(args.open_app))
        if args.open_file is not None:
            print(await Play_file(args.open_file))
        if all(v is None for v in vars(args).values()):
            print("Jarvis utilities ready. Import from this module in your Agent runner.")
            print("Tools:", [t.__name__ for t in get_all_tools()])
            print("Instructions prompt loaded.")

    asyncio.run(_run())



# --- Setup camera and hand tracking ---
cam = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils
screen_w, screen_h = pyautogui.size()

last_pinch_time = 0
pinch_count = 0
dragging = False
pinch_start_time = 0
pinching = False
active = False  # Jarvis active state

# --- Speech recognition in a separate thread ---
def listen_commands():
    global active
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    while True:
        with mic as source:
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio).lower()
            if "jarvis active" in command:
                active = True
                print("Jarvis Activated ✅")
            elif "jarvis deactivate" in command:
                active = False
                print("Jarvis Deactivated ❌")
        except:
            pass  # Ignore recognition errors

# Start voice listener in background
threading.Thread(target=listen_commands, daemon=True).start()

# --- Main loop ---
while True:
    _, frame = cam.read()
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    output = hands.process(rgb_frame)
    frame_h, frame_w, _ = frame.shape

    if active and output.multi_hand_landmarks:
        hand_landmarks = output.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
        landmarks = hand_landmarks.landmark

        thumb_tip = landmarks[4]
        index_tip = landmarks[8]

        x1, y1 = int(thumb_tip.x * frame_w), int(thumb_tip.y * frame_h)
        x2, y2 = int(index_tip.x * frame_w), int(index_tip.y * frame_h)

        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
        pyautogui.moveTo(screen_w * (cx / frame_w), screen_h * (cy / frame_h))

        distance = math.hypot(x2 - x1, y2 - y1)
        current_time = time.time()

        if distance < 30:
            if not pinching:
                pinching = True
                pinch_start_time = current_time
            else:
                if not dragging and (current_time - pinch_start_time) > 0.2:
                    pyautogui.mouseDown()
                    dragging = True
        else:
            if pinching:
                pinching = False
                pinch_duration = current_time - pinch_start_time
                if dragging:
                    pyautogui.mouseUp()
                    dragging = False
                    pinch_count = 0
                else:
                    if pinch_duration < 0.2:
                        pinch_count += 1
                        last_pinch_time = current_time
            else:
                if pinch_count == 1 and current_time - last_pinch_time >= 0.5:
                    pyautogui.rightClick()
                    pinch_count = 0
                elif pinch_count == 2:
                    pyautogui.click()
                    pinch_count = 0

    elif not active:
        # Reset dragging and pinch count when Jarvis is deactivated
        if dragging:
            pyautogui.mouseUp()
            dragging = False
            pinch_count = 0

    cv2.imshow('Pinch Controlled Mouse', frame)
    cv2.waitKey(1)