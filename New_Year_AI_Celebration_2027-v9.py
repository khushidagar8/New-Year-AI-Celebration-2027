
import tkinter as tk
import random
import math

root = tk.Tk()
root.title("NEW YEAR 2027 GRAND CELEBRATION")
root.geometry("1000x700")
root.configure(bg="#050816")

canvas = tk.Canvas(
    root,
    width=1000,
    height=700,
    bg="#050816",
    highlightthickness=0
)
canvas.pack(fill="both", expand=True)

colors = [
    "#FFD700", "#FF1744", "#00E5FF",
    "#E040FB", "#76FF03", "#FF9100",
    "#FFFFFF", "#FF4081"
]

fireworks_running = False
confetti = []

def launch_firework():
    if not fireworks_running:
        return

    x = random.randint(100, 900)
    y = random.randint(100, 400)
    color = random.choice(colors)

    for i in range(45):
        angle = math.radians(i * 8)
        distance = random.randint(45, 125)

        x2 = x + math.cos(angle) * distance
        y2 = y + math.sin(angle) * distance

        particle = canvas.create_oval(
            x2, y2, x2 + 5, y2 + 5,
            fill=color,
            outline=""
        )

        canvas.after(
            1200,
            lambda p=particle: canvas.delete(p)
        )

    root.after(random.randint(400, 900), launch_firework)

def start_party():
    global fireworks_running

    if fireworks_running:
        return

    fireworks_running = True
    party_status.config(text="🎉 PARTY MODE ACTIVATED! 🎉")
    launch_firework()
    animate_confetti()

def animate_confetti():
    if not fireworks_running:
        return

    for _ in range(12):
        x = random.randint(0, 1000)
        y = random.randint(0, 700)
        color = random.choice(colors)

        piece = canvas.create_oval(
            x, y, x + 7, y + 7,
            fill=color,
            outline=""
        )
        confetti.append(piece)

    if len(confetti) > 150:
        old = confetti.pop(0)
        canvas.delete(old)

    root.after(400, animate_confetti)

def stop_party():
    global fireworks_running
    fireworks_running = False
    party_status.config(text="Celebration Paused")

canvas.create_text(
    500, 65,
    text="HAPPY NEW YEAR",
    fill="#00E5FF",
    font=("Arial", 38, "bold")
)

canvas.create_text(
    500, 165,
    text="2027",
    fill="#FFD700",
    font=("Arial", 100, "bold")
)

canvas.create_text(
    500, 260,
    text="✨ A NEW YEAR • NEW DREAMS • NEW BEGINNINGS ✨",
    fill="white",
    font=("Arial", 15, "bold")
)

canvas.create_text(
    500, 350,
    text="🎆 LET THE SKY SHINE! 🎆",
    fill="#FF4081",
    font=("Arial", 27, "bold")
)

start_button = tk.Button(
    root,
    text="🎆 START GRAND FIREWORKS",
    font=("Arial", 16, "bold"),
    bg="#7C4DFF",
    fg="white",
    padx=20,
    pady=12,
    command=start_party
)
canvas.create_window(500, 470, window=start_button)

stop_button = tk.Button(
    root,
    text="STOP CELEBRATION",
    font=("Arial", 12, "bold"),
    bg="#D32F2F",
    fg="white",
    padx=15,
    pady=8,
    command=stop_party
)
canvas.create_window(500, 545, window=stop_button)

party_status = tk.Label(
    root,
    text="Ready for the New Year celebration!",
    font=("Arial", 14, "bold"),
    fg="#FFD700",
    bg="#050816"
)
canvas.create_window(500, 620, window=party_status)

root.mainloop()
