import time
import random
import threading
import pyautogui
import pyperclip
import os

SENTENCES_FILE = "sentences.txt"
CONFIG_FILE = "config.txt"
USED_FILE = "used_sentences.txt"

running = False
used_sentences = []
click_position = None


# ---------------- FILE PATH HELP ----------------
import sys

def base_path():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def path(file):
    return os.path.join(base_path(), file)


# ---------------- LOAD/SAVE SENTENCES ----------------
def load_sentences():
    p = path(SENTENCES_FILE)
    if not os.path.exists(p):
        return []
    with open(p, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def load_delay():
    p = path(CONFIG_FILE)
    if not os.path.exists(p):
        return 5
    try:
        with open(p, "r", encoding="utf-8") as f:
            return float(f.read().strip())
    except:
        return 5


def load_used():
    global used_sentences
    p = path(USED_FILE)

    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            used_sentences = [line.strip() for line in f if line.strip()]
    else:
        used_sentences = []


def save_used():
    p = path(USED_FILE)
    with open(p, "w", encoding="utf-8") as f:
        for s in used_sentences:
            f.write(s + "\n")


# ---------------- LOGIC ----------------
def get_sentence(sentences):
    global used_sentences

    if len(used_sentences) >= len(sentences):
        used_sentences = []

    available = [s for s in sentences if s not in used_sentences]

    if not available:
        used_sentences = []
        available = sentences.copy()

    chosen = random.choice(available)
    used_sentences.append(chosen)
    save_used()

    return chosen


def send_message(text):
    global click_position

    if click_position:
        pyautogui.moveTo(click_position[0], click_position[1], duration=0.1)
        pyautogui.click()

    pyperclip.copy(text)
    time.sleep(0.05)

    pyautogui.hotkey("ctrl", "v")
    pyautogui.press("enter")


# ---------------- THREAD LOOP ----------------
def spam_loop():
    global running

    while True:
        if running:
            sentences = load_sentences()

            if not sentences:
                print("[ERROR] No sentences found.")
                time.sleep(1)
                continue

            delay = load_delay()
            message = get_sentence(sentences)

            send_message(message)

            print(f'Message "{message}" printed')

            time.sleep(delay)
        else:
            time.sleep(0.1)


# ---------------- CLICK POSITION SELECT ----------------
def get_click_position():
    print("\nClick anywhere to set mouse position...")

    pos = []

    def capture(x, y, button, pressed):
        if pressed:
            pos.append((x, y))
            return False

    import pynput.mouse as mouse

    with mouse.Listener(on_click=capture) as listener:
        listener.join()

    return pos[0]


# ---------------- COMMAND LOOP ----------------
def command_loop():
    global running, click_position

    load_used()

    while True:
        cmd = input("> ").strip().lower()

        if cmd == "start":
            if not click_position:
                click_position = get_click_position()
                print(f"[INFO] Position set: {click_position}")

            running = True
            print("[INFO] Started")

        elif cmd == "stop":
            running = False
            print("[INFO] Stopped")

        elif cmd == "quit":
            save_used()
            print("[INFO] Exiting")
            os._exit(0)

        else:
            print("Commands: start | stop | quit")


# ---------------- MAIN ----------------
print("=== Sentence Bot ===")
print("Commands: start | stop | quit")

threading.Thread(target=spam_loop, daemon=True).start()
command_loop()