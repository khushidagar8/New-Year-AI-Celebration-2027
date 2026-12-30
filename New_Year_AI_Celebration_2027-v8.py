
import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import random

root = tk.Tk()
root.title("NEW YEAR AI CELEBRATION 2027")
root.geometry("1000x700")
root.configure(bg="#07152B")
root.resizable(False, False)

goals = []
goal_count = 0
quote_count = 0
card_count = 0

quotes = [
    "Dream big and achieve bigger!",
    "Keep learning and growing!",
    "Your future starts today!",
    "Never stop believing in yourself!",
    "Every small step matters!"
]

def update_clock():
    clock.config(
        text=datetime.now().strftime("%d-%m-%Y  |  %I:%M:%S %p")
    )
    root.after(1000, update_clock)

def update_dashboard():
    goal_value.config(text=str(goal_count))
    quote_value.config(text=str(quote_count))
    card_value.config(text=str(card_count))

    progress = min(goal_count * 10, 100)
    progress_bar.config(
        text=f"GOAL PROGRESS: {progress}%"
    )

def add_goal():
    global goal_count

    goal = goal_entry.get().strip()

    if not goal:
        messagebox.showwarning("Warning", "Enter a goal!")
        return

    goals.append(goal)
    goal_list.insert(tk.END, "★ " + goal)
    goal_entry.delete(0, tk.END)

    goal_count += 1
    update_dashboard()

def generate_quote():
    global quote_count

    quote_label.config(text=random.choice(quotes))
    quote_count += 1
    update_dashboard()

def create_greeting():
    global card_count

    name = name_entry.get().strip()

    if not name:
        messagebox.showwarning("Warning", "Enter your name!")
        return

    card_label.config(
        text=f"🎊 HAPPY NEW YEAR 2027 🎊\n\n"
             f"Dear {name},\n"
             "May your year be full of happiness,\n"
             "success and new achievements!"
    )

    card_count += 1
    update_dashboard()

def countdown():
    target = datetime(2027, 1, 1)
    difference = target - datetime.now()

    if difference.total_seconds() <= 0:
        timer.config(text="HAPPY NEW YEAR 2027!")
        return

    hours, rem = divmod(difference.seconds, 3600)
    minutes, seconds = divmod(rem, 60)

    timer.config(
        text=f"{difference.days} DAYS | "
             f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    )

    root.after(1000, countdown)

title = tk.Label(
    root,
    text="NEW YEAR AI CELEBRATION DASHBOARD",
    font=("Arial", 23, "bold"),
    fg="#00E5FF",
    bg="#07152B"
)
title.pack(pady=12)

clock = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    fg="#FFD700",
    bg="#07152B"
)
clock.pack()

year = tk.Label(
    root,
    text="2027",
    font=("Arial", 45, "bold"),
    fg="#FFD700",
    bg="#07152B"
)
year.pack()

timer = tk.Label(
    root,
    text="Loading...",
    font=("Arial", 16, "bold"),
    fg="#00FFCC",
    bg="#102544",
    padx=20,
    pady=8
)
timer.pack(pady=8)

tk.Label(
    root,
    text="📊 CELEBRATION ANALYTICS",
    font=("Arial", 17, "bold"),
    fg="white",
    bg="#07152B"
).pack(pady=8)

stats = tk.Frame(root, bg="#07152B")
stats.pack(pady=5)

for index, (heading, variable) in enumerate([
    ("TOTAL GOALS", "goal"),
    ("QUOTES GENERATED", "quote"),
    ("GREETING CARDS", "card")
]):
    panel = tk.Frame(
        stats, bg="#102544",
        padx=25, pady=12
    )
    panel.grid(row=0, column=index, padx=10)

    tk.Label(
        panel, text=heading,
        font=("Arial", 10, "bold"),
        fg="#00E5FF", bg="#102544"
    ).pack()

    value = tk.Label(
        panel, text="0",
        font=("Arial", 25, "bold"),
        fg="#FFD700", bg="#102544"
    )
    value.pack()

    if variable == "goal":
        goal_value = value
    elif variable == "quote":
        quote_value = value
    else:
        card_value = value

tk.Label(
    root,
    text="🎯 NEW YEAR GOALS",
    font=("Arial", 15, "bold"),
    fg="#FFD700",
    bg="#07152B"
).pack(pady=8)

goal_entry = tk.Entry(
    root, font=("Arial", 12),
    width=30, justify="center"
)
goal_entry.pack(pady=4)

tk.Button(
    root, text="ADD GOAL +",
    bg="#007BFF", fg="white",
    command=add_goal
).pack(pady=4)

goal_list = tk.Listbox(
    root, width=45, height=3,
    bg="#102544", fg="white"
)
goal_list.pack(pady=5)

progress_bar = tk.Label(
    root,
    text="GOAL PROGRESS: 0%",
    font=("Arial", 11, "bold"),
    fg="#00FFCC",
    bg="#07152B"
)
progress_bar.pack(pady=5)

tk.Button(
    root, text="GENERATE MOTIVATION ✨",
    bg="#7C4DFF", fg="white",
    command=generate_quote
).pack(pady=5)

quote_label = tk.Label(
    root,
    text="Your success story starts today!",
    fg="white", bg="#07152B",
    font=("Arial", 11)
)
quote_label.pack(pady=5)

name_entry = tk.Entry(
    root, font=("Arial", 11),
    width=25, justify="center"
)
name_entry.pack(pady=5)
name_entry.insert(0, "Enter Your Name")

tk.Button(
    root, text="CREATE NEW YEAR GREETING 🎁",
    bg="#008B8B", fg="white",
    command=create_greeting
).pack(pady=5)

card_label = tk.Label(
    root, text="Your greeting will appear here!",
    fg="#00FFCC", bg="#102544",
    font=("Arial", 11),
    padx=10, pady=8
)
card_label.pack(pady=5)

update_clock()
countdown()
update_dashboard()

root.mainloop()
