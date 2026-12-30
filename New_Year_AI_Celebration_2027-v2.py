
import tkinter as tk
import random
import math
from datetime import datetime

root = tk.Tk()
root.title("NEW YEAR AI CELEBRATION 2027")
root.geometry("1000x650")
root.configure(bg="#07152B")
root.resizable(False, False)

colors = ["#FFD700", "#00E5FF", "#FF4081",
          "#7C4DFF", "#00FF99", "#FF5722"]

canvas = tk.Canvas(
    root,
    width=960,
    height=330,
    bg="#07152B",
    highlightthickness=0
)
canvas.pack(pady=15)

def create_firework():
    x = random.randint(70, 890)
    y = random.randint(60, 280)
    color = random.choice(colors)

    for i in range(18):
        angle = math.radians(i * 20)
        distance = random.randint(35, 100)

        x2 = x + math.cos(angle) * distance
        y2 = y + math.sin(angle) * distance

        line = canvas.create_line(
            x, y, x2, y2,
            fill=color,
            width=3
        )

        canvas.after(
            900,
            lambda item=line: canvas.delete(item)
        )

    root.after(700, create_firework)

def countdown():
    target = datetime(2027, 1, 1)
    difference = target - datetime.now()

    if difference.total_seconds() <= 0:
        timer.config(text="HAPPY NEW YEAR 2027!")
        return

    days = difference.days
    hours, rem = divmod(difference.seconds, 3600)
    minutes, seconds = divmod(rem, 60)

    timer.config(
        text=f"{days} DAYS | {hours:02d}:{minutes:02d}:{seconds:02d}"
    )

    root.after(1000, countdown)

def start_celebration():
    greeting.config(
        text="🎊 LET THE CELEBRATION BEGIN! 🎊"
    )
    create_firework()

title = tk.Label(
    root,
    text="NEW YEAR AI CELEBRATION",
    font=("Arial", 25, "bold"),
    fg="#00E5FF",
    bg="#07152B"
)
title.pack(pady=10)

year = tk.Label(
    root,
    text="2027",
    font=("Arial", 65, "bold"),
    fg="#FFD700",
    bg="#07152B"
)
year.pack()

timer = tk.Label(
    root,
    text="Loading...",
    font=("Arial", 20, "bold"),
    fg="#00FFCC",
    bg="#102544",
    padx=20,
    pady=12
)
timer.pack(pady=10)

greeting = tk.Label(
    root,
    text="A New Beginning • A New Journey",
    font=("Arial", 14, "bold"),
    fg="white",
    bg="#07152B"
)
greeting.pack(pady=8)

button = tk.Button(
    root,
    text="START CELEBRATION 🎉",
    font=("Arial", 14, "bold"),
    bg="#007BFF",
    fg="white",
    padx=20,
    pady=10,
    command=start_celebration
)
button.pack(pady=8)

countdown()
root.mainloop()
