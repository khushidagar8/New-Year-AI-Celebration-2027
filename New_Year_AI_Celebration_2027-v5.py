
import tkinter as tk
import random
from datetime import datetime

root = tk.Tk()
root.title("NEW YEAR AI CELEBRATION 2027")
root.geometry("1000x700")
root.configure(bg="#07152B")
root.resizable(False, False)

themes = {
    "Ocean Blue": "#07152B",
    "Royal Purple": "#241044",
    "Dark Green": "#082B25",
    "Midnight": "#101018"
}

quotes = [
    "Believe in yourself and make it happen!",
    "Dream big, work hard and stay focused!",
    "Every new day brings a new opportunity!",
    "Success starts with a positive mindset!",
    "Keep learning, growing and shining!"
]

current_theme = "#07152B"
blink_state = True

def change_theme(name):
    global current_theme
    current_theme = themes[name]
    root.configure(bg=current_theme)

    for widget in root.winfo_children():
        if isinstance(widget, tk.Label):
            widget.configure(bg=current_theme)

def generate_quote():
    quote_label.config(text=random.choice(quotes))

def add_goal():
    goal = goal_entry.get().strip()
    if goal:
        goals_list.insert(tk.END, "★ " + goal)
        goal_entry.delete(0, tk.END)
        status.config(text="Goal added successfully!")

def blink_title():
    global blink_state
    blink_state = not blink_state

    title.config(
        fg="#FFD700" if blink_state else "#00E5FF"
    )
    root.after(700, blink_title)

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

title = tk.Label(
    root,
    text="NEW YEAR AI CELEBRATION",
    font=("Arial", 24, "bold"),
    fg="#FFD700",
    bg=current_theme
)
title.pack(pady=12)

year = tk.Label(
    root,
    text="2027",
    font=("Arial", 55, "bold"),
    fg="#00E5FF",
    bg=current_theme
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
    text="🎨 CHOOSE YOUR CELEBRATION THEME",
    font=("Arial", 14, "bold"),
    fg="white",
    bg=current_theme
).pack(pady=8)

theme_menu = tk.StringVar(value="Ocean Blue")

tk.OptionMenu(
    root,
    theme_menu,
    *themes.keys(),
    command=change_theme
).pack(pady=5)

tk.Label(
    root,
    text="🎯 MY NEW YEAR GOALS",
    font=("Arial", 17, "bold"),
    fg="#FFD700",
    bg=current_theme
).pack(pady=8)

goal_entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=35,
    justify="center"
)
goal_entry.pack(pady=5)

tk.Button(
    root,
    text="ADD GOAL +",
    bg="#007BFF",
    fg="white",
    command=add_goal
).pack(pady=5)

goals_list = tk.Listbox(
    root,
    width=45,
    height=3,
    bg="#102544",
    fg="white",
    font=("Arial", 11)
)
goals_list.pack(pady=5)

status = tk.Label(
    root,
    text="Make your dreams your goals!",
    fg="#00FFCC",
    bg=current_theme
)
status.pack(pady=5)

tk.Label(
    root,
    text="💡 DAILY MOTIVATION",
    font=("Arial", 15, "bold"),
    fg="#FFD700",
    bg=current_theme
).pack(pady=5)

quote_label = tk.Label(
    root,
    text="A new year, a new opportunity!",
    font=("Arial", 12),
    fg="white",
    bg=current_theme
)
quote_label.pack(pady=5)

tk.Button(
    root,
    text="NEW MOTIVATIONAL QUOTE ✨",
    bg="#7C4DFF",
    fg="white",
    command=generate_quote
).pack(pady=8)

countdown()
blink_title()
root.mainloop()
