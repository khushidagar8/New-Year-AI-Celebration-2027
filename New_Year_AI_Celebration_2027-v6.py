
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
    "Dark Green": "#082B25"
}

quotes = [
    "Dream big and achieve bigger!",
    "Keep learning and keep growing!",
    "Every ending brings a new beginning!",
    "Make this year full of achievements!",
    "Believe in your beautiful journey!"
]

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

def generate_quote():
    quote_label.config(text=random.choice(quotes))

def change_theme(name):
    root.configure(bg=themes[name])

def generate_card():
    sender = sender_entry.get().strip()
    receiver = receiver_entry.get().strip()

    if not sender or not receiver:
        card_result.config(
            text="Please enter both names!"
        )
        return

    card_result.config(
        text=(
            "🎊 HAPPY NEW YEAR 2027 🎊\n\n"
            f"Dear {receiver},\n\n"
            "May this New Year bring you\n"
            "happiness, success and endless opportunities.\n\n"
            "Keep dreaming. Keep achieving.\n\n"
            f"Best Wishes,\n{sender} ❤️"
        )
    )

title = tk.Label(
    root,
    text="NEW YEAR AI CELEBRATION",
    font=("Arial", 24, "bold"),
    fg="#FFD700",
    bg="#07152B"
)
title.pack(pady=12)

year = tk.Label(
    root,
    text="2027",
    font=("Arial", 50, "bold"),
    fg="#00E5FF",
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
    text="🎨 SELECT YOUR THEME",
    font=("Arial", 13, "bold"),
    fg="white",
    bg="#07152B"
).pack(pady=5)

theme_var = tk.StringVar(value="Ocean Blue")

tk.OptionMenu(
    root, theme_var, *themes.keys(),
    command=change_theme
).pack()

tk.Label(
    root,
    text="🎁 CREATE YOUR NEW YEAR GREETING CARD",
    font=("Arial", 17, "bold"),
    fg="#FFD700",
    bg="#07152B"
).pack(pady=12)

sender_entry = tk.Entry(
    root, font=("Arial", 12),
    width=30, justify="center"
)
sender_entry.pack(pady=5)
sender_entry.insert(0, "Your Name")

receiver_entry = tk.Entry(
    root, font=("Arial", 12),
    width=30, justify="center"
)
receiver_entry.pack(pady=5)
receiver_entry.insert(0, "Receiver Name")

tk.Button(
    root,
    text="CREATE GREETING CARD ✨",
    font=("Arial", 12, "bold"),
    bg="#7C4DFF",
    fg="white",
    command=generate_card
).pack(pady=10)

card_result = tk.Label(
    root,
    text="Your greeting card will appear here!",
    font=("Arial", 12, "bold"),
    fg="#00FFCC",
    bg="#102544",
    padx=20,
    pady=15,
    wraplength=750,
    justify="center"
)
card_result.pack(pady=10)

quote_label = tk.Label(
    root,
    text="Make every moment count!",
    font=("Arial", 12, "italic"),
    fg="white",
    bg="#07152B"
)
quote_label.pack(pady=5)

tk.Button(
    root,
    text="GET MOTIVATION 💡",
    bg="#007BFF",
    fg="white",
    command=generate_quote
).pack(pady=5)

countdown()
root.mainloop()
