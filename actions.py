import webbrowser
import os
from chatgpt import ask_gpt
from memory import remember, recall


def handle_command(command):
    command = command.strip()

    if not command:
        return "Please type or say something."

    lower = command.lower()

    # =========================
    # MEMORY COMMANDS
    # =========================
    if "my name is" in lower:
        name = lower.replace("my name is", "").strip()
        remember("name", name)
        return f"Nice to meet you, {name} 😊 I will remember you."

    if "what is my name" in lower:
        name = recall("name")
        if name:
            return f"Your name is {name} 😄"
        else:
            return "I don't know your name yet."

    # =========================
    # OPEN ANYTHING
    # =========================
    if lower.startswith("open "):
        item = command[5:].strip()

        # Try website
        try:
            webbrowser.open(f"https://www.{item}.com")
            return f"Opening {item}"
        except:
            pass

        # Try system app
        try:
            os.system(item)
            return f"Opening {item}"
        except:
            return "I could not open that."

    # =========================
    # EVERYTHING ELSE → CHATGPT
    # =========================
    return ask_gpt(command)
