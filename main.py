import tkinter as tk
from PIL import Image, ImageTk
import sys
import os
import threading
import voice

from actions import handle_command
from voice import speak, speaking, listen, listen_for_wake_word

# ===============================
# PyInstaller image path helper
# ===============================
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# ===============================
# Window setup
# ===============================
root = tk.Tk()
root.title("Desktop Assistant")
root.geometry("800x450")
root.configure(bg="#ffffff")
root.resizable(False, False)

# ===============================
# Left frame (Avatar)
# ===============================
left = tk.Frame(root, bg="#ffffff", width=250)
left.pack(side="left", fill="y")

# ===============================
# Load images
# ===============================
open_img = ImageTk.PhotoImage(
    Image.open(resource_path("images/image_open.png")).resize((220, 220))
)
closed_img = ImageTk.PhotoImage(
    Image.open(resource_path("images/image_closed.png")).resize((220, 220))
)
talk_open_img = ImageTk.PhotoImage(
    Image.open(resource_path("images/talk_open.png")).resize((220, 220))
)
talk_closed_img = ImageTk.PhotoImage(
    Image.open(resource_path("images/talk_closed.png")).resize((220, 220))
)

img_label = tk.Label(left, image=open_img, bg="#f7f8fb")
img_label.pack(pady=40)

# ===============================
# SINGLE animation controller
# ===============================
blink_open = True

def speak_with_animation(text):
    def animate():
        if voice.speaking:
            img_label.config(image=talk_open_img )
            root.after(120, lambda: img_label.config(image=
talk_closed_img))
            root.after(240, animate)
        else:
            img_label.config(image=open_img)

    animate()
    voice.speak(text)


# ===============================
# Right frame (Chat UI)
# ===============================
right = tk.Frame(root, bg="#050608")
right.pack(side="right", fill="both", expand=True)

title = tk.Label(
    right,
    text="Desktop Assistant",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#121d38"
)
title.pack(pady=10)

# ===============================
# User input
# ===============================
user_entry = tk.Entry(
    right,
    font=("Arial", 14),
    bg="#1A1B29",
    fg="white",
    insertbackground="white"
)

user_entry.pack(fill="x", padx=20, pady=10)

# ===============================
# Chat box
# ===============================
chat = tk.Text(
    right,
    height=8,
    font=("Arial", 13),
    wrap="word",
    bg="#22263E",        # dark background
    fg="white",          # white text
    insertbackground="white"
)

chat.pack(fill="both", padx=20, pady=10)

# ===============================
# Send button
# ===============================
def send():
    command = user_entry.get().strip()
    if not command:
        return

    chat.insert(tk.END, f"You: {command}\n")
    response = handle_command(command)
    chat.insert(tk.END, f"Assistant: {response}\n\n")
    chat.see(tk.END)

    threading.Thread(target=speak, args=(response,), daemon=True).start()
    user_entry.delete(0, tk.END)

# ===============================
# Mic button
# ===============================
def mic():
    chat.insert(tk.END, "Listening...\n")
    chat.see(tk.END)

    command = listen()
    if not command:
        chat.insert(tk.END, "Assistant: I could not hear you.\n\n")
        return

    chat.insert(tk.END, f"You: {command}\n")
    response = handle_command(command)
    chat.insert(tk.END, f"Assistant: {response}\n\n")
    chat.see(tk.END)

    threading.Thread(target=speak, args=(response,), daemon=True).start()

# ===============================
# Buttons
# ===============================
btn_frame = tk.Frame(right, bg="#0f172a")
btn_frame.pack(pady=10)

send_btn = tk.Button(btn_frame, text="Send", width=10, command=send)
send_btn.pack(side="left", padx=10)

mic_btn = tk.Button(btn_frame, text="🎤 Mic", width=10, command=mic)
mic_btn.pack(side="left", padx=10)

# ===============================
# Wake word listener
# ===============================
def wake_listener():
    while True:
        listen_for_wake_word()
        root.after(0, mic)

threading.Thread(target=wake_listener, daemon=True).start()

# ===============================
# Run app
# ===============================
root.mainloop()
