
import tkinter as tk
import random
from datetime import datetime

root = tk.Tk()
root.title("NEW YEAR AI CELEBRATION 2027")
root.geometry("1000x700")
root.configure(bg="#07152B")
root.resizable(False, False)

quotes = [
    "Believe in yourself and make it happen!",
    "Every day is a new opportunity to grow.",
    "Dream big, work hard and stay focused.",
    "Your future is created by what you do today.",
    "Small steps lead to great achievements.",
    "Never stop learning and exploring."
]

def generate_quote():
    quote_label.config(text=random.choice(quotes))

def add_goal():
    goal = goal_entry.get().strip()

    if goal:
        goals_list.insert(tk.END, "★ " + goal)
        goal_entry.delete(0, tk.END)
        status.config(text="Your goal has been added!")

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

header = tk.Label(
    root,
    text="NEW YEAR AI CELEBRATION 2027",
    font=("Arial", 25, "bold"),
    fg="#00E5FF",
    bg="#07152B"
)
header.pack(pady=15)

year = tk.Label(
    root,
    text="2027",
    font=("Arial", 55, "bold"),
    fg="#FFD700",
    bg="#07152B"
)
year.pack()

timer = tk.Label(
    root,
    text="Loading...",
    font=("Arial", 17, "bold"),
    fg="#00FFCC",
    bg="#102544",
    padx=20,
    pady=10
)
timer.pack(pady=10)

tk.Label(
    root,
    text="🎯 MY NEW YEAR GOALS",
    font=("Arial", 19, "bold"),
    fg="#FFD700",
    bg="#07152B"
).pack(pady=10)

goal_entry = tk.Entry(
    root,
    font=("Arial", 13),
    width=35,
    justify="center"
)
goal_entry.pack(pady=5)
goal_entry.insert(0, "Enter your goal here")

tk.Button(
    root,
    text="ADD MY GOAL +",
    font=("Arial", 12, "bold"),
    bg="#007BFF",
    fg="white",
    command=add_goal
).pack(pady=8)

goals_list = tk.Listbox(
    root,
    width=55,
    height=5,
    font=("Arial", 12),
    bg="#102544",
    fg="white",
    selectbackground="#7C4DFF"
)
goals_list.pack(pady=8)

status = tk.Label(
    root,
    text="Write your dreams and turn them into goals!",
    font=("Arial", 11),
    fg="#00FFCC",
    bg="#07152B"
)
status.pack(pady=5)

tk.Label(
    root,
    text="💡 DAILY MOTIVATION",
    font=("Arial", 17, "bold"),
    fg="#FFD700",
    bg="#07152B"
).pack(pady=8)

quote_label = tk.Label(
    root,
    text="Your journey to success starts today!",
    font=("Arial", 13, "italic"),
    fg="white",
    bg="#07152B",
    wraplength=800
)
quote_label.pack(pady=8)

tk.Button(
    root,
    text="GENERATE MOTIVATION ✨",
    font=("Arial", 12, "bold"),
    bg="#7C4DFF",
    fg="white",
    command=generate_quote
).pack(pady=10)

countdown()
root.mainloop()
