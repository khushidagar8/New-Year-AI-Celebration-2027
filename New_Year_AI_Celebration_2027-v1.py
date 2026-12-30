
import tkinter as tk
from datetime import datetime

root = tk.Tk()
root.title("NEW YEAR AI CELEBRATION 2027")
root.geometry("1000x650")
root.configure(bg="#07152B")
root.resizable(False, False)

def countdown():
    now = datetime.now()
    target = datetime(2027, 1, 1, 0, 0, 0)
    difference = target - now

    if difference.total_seconds() <= 0:
        timer.config(
            text="🎉 HAPPY NEW YEAR 2027! 🎉"
        )
        return

    days = difference.days
    hours, remainder = divmod(difference.seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    timer.config(
        text=f"{days} DAYS   {hours:02d} HOURS\n"
             f"{minutes:02d} MINUTES   {seconds:02d} SECONDS"
    )

    root.after(1000, countdown)

def start_celebration():
    greeting.config(
        text="🎊 LET THE CELEBRATION BEGIN! 🎊"
    )

title = tk.Label(
    root,
    text="NEW YEAR AI CELEBRATION",
    font=("Arial", 25, "bold"),
    fg="#00E5FF",
    bg="#07152B"
)
title.pack(pady=35)

year = tk.Label(
    root,
    text="2027",
    font=("Arial", 85, "bold"),
    fg="#FFD700",
    bg="#07152B"
)
year.pack()

subtitle = tk.Label(
    root,
    text="COUNTDOWN TO A NEW BEGINNING",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#07152B"
)
subtitle.pack(pady=15)

timer = tk.Label(
    root,
    text="Loading...",
    font=("Arial", 24, "bold"),
    fg="#00FFCC",
    bg="#102544",
    padx=30,
    pady=30
)
timer.pack(pady=20)

button = tk.Button(
    root,
    text="START CELEBRATION 🎉",
    font=("Arial", 15, "bold"),
    bg="#007BFF",
    fg="white",
    padx=25,
    pady=12,
    command=start_celebration
)
button.pack(pady=15)

greeting = tk.Label(
    root,
    text="Get Ready For New Dreams!",
    font=("Arial", 14, "bold"),
    fg="#FFD700",
    bg="#07152B"
)
greeting.pack(pady=15)

def update():
    countdown()

update()

root.mainloop()
