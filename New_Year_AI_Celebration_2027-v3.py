
import tkinter as tk
import random
import math
from datetime import datetime

root = tk.Tk()
root.title("NEW YEAR AI CELEBRATION 2027")
root.geometry("1000x700")
root.configure(bg="#07152B")
root.resizable(False, False)

colors = ["#FFD700", "#00E5FF", "#FF4081",
          "#7C4DFF", "#00FF99"]

canvas = tk.Canvas(
    root, width=900, height=220,
    bg="#07152B", highlightthickness=0
)
canvas.pack(pady=10)

def fireworks():
    x = random.randint(50, 850)
    y = random.randint(40, 180)
    color = random.choice(colors)

    for i in range(18):
        angle = math.radians(i * 20)
        distance = random.randint(30, 85)

        x2 = x + math.cos(angle) * distance
        y2 = y + math.sin(angle) * distance

        line = canvas.create_line(
            x, y, x2, y2, fill=color, width=3
        )

        canvas.after(900, lambda item=line:
                     canvas.delete(item))

    root.after(700, fireworks)

def countdown():
    target = datetime(2027, 1, 1)
    diff = target - datetime.now()

    if diff.total_seconds() <= 0:
        timer.config(text="HAPPY NEW YEAR 2027!")
        return

    hours, rem = divmod(diff.seconds, 3600)
    minutes, seconds = divmod(rem, 60)

    timer.config(
        text=f"{diff.days} DAYS | "
             f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    )
    root.after(1000, countdown)

def generate_wish():
    name = name_entry.get().strip()

    if not name:
        result.config(text="Please enter your name!")
        return

    wishes = [
        "May your dreams turn into reality!",
        "May success and happiness follow you!",
        "May this year bring new opportunities!",
        "Keep learning, growing and shining!",
        "May every new day bring new achievements!"
    ]

    wish = random.choice(wishes)

    result.config(
        text=f"Dear {name},\n\n"
             f"Happy New Year 2027! 🎉\n\n"
             f"{wish}\n\n"
             "Have a wonderful year ahead!"
    )

def start_celebration():
    greeting.config(text="🎊 CELEBRATION STARTED! 🎊")
    fireworks()

title = tk.Label(
    root,
    text="NEW YEAR AI CELEBRATION 2027",
    font=("Arial", 25, "bold"),
    fg="#00E5FF", bg="#07152B"
)
title.pack(pady=5)

year = tk.Label(
    root, text="2027",
    font=("Arial", 55, "bold"),
    fg="#FFD700", bg="#07152B"
)
year.pack()

timer = tk.Label(
    root, text="Loading...",
    font=("Arial", 18, "bold"),
    fg="#00FFCC", bg="#102544",
    padx=20, pady=10
)
timer.pack(pady=8)

greeting = tk.Label(
    root,
    text="A New Beginning • A New Journey",
    font=("Arial", 13, "bold"),
    fg="white", bg="#07152B"
)
greeting.pack()

button = tk.Button(
    root, text="START CELEBRATION 🎉",
    font=("Arial", 12, "bold"),
    bg="#007BFF", fg="white",
    command=start_celebration
)
button.pack(pady=8)

tk.Label(
    root, text="AI NEW YEAR WISHES GENERATOR",
    font=("Arial", 18, "bold"),
    fg="#FFD700", bg="#07152B"
).pack(pady=10)

name_entry = tk.Entry(
    root, font=("Arial", 14),
    width=30, justify="center"
)
name_entry.pack(pady=5)
name_entry.insert(0, "Enter Your Name")

generate_button = tk.Button(
    root, text="GENERATE MY WISH ✨",
    font=("Arial", 12, "bold"),
    bg="#7C4DFF", fg="white",
    command=generate_wish
)
generate_button.pack(pady=8)

result = tk.Label(
    root, text="Your special New Year wish will appear here.",
    font=("Arial", 12),
    fg="#00FFCC", bg="#07152B",
    wraplength=750, justify="center"
)
result.pack(pady=12)

countdown()
root.mainloop()
