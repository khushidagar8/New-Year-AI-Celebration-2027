
import tkinter as tk
from tkinter import filedialog, messagebox
from datetime import datetime
import html
import random

root = tk.Tk()
root.title("NEW YEAR AI CELEBRATION 2027")
root.geometry("1000x700")
root.configure(bg="#07152B")
root.resizable(False, False)

generated_card = ""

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

def generate_card():
    global generated_card

    sender = sender_entry.get().strip()
    receiver = receiver_entry.get().strip()

    if not sender or not receiver:
        messagebox.showwarning(
            "Missing Information",
            "Please enter both names!"
        )
        return

    generated_card = (
        f"Dear {receiver},\n\n"
        "May this New Year bring you happiness,\n"
        "success and endless opportunities.\n\n"
        "Keep dreaming. Keep achieving.\n\n"
        f"Best Wishes,\n{sender}"
    )

    card_result.config(text=generated_card)
    status.config(text="Greeting card created successfully!")

def save_card():
    if not generated_card:
        messagebox.showwarning(
            "No Card",
            "Please create your greeting card first!"
        )
        return

    sender = html.escape(sender_entry.get().strip())
    receiver = html.escape(receiver_entry.get().strip())
    message = html.escape(generated_card)

    content = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Happy New Year 2027</title>
<style>
body {{
    background: #07152B;
    color: white;
    font-family: Arial;
    text-align: center;
    padding: 50px 15px;
}}
.card {{
    background: linear-gradient(135deg, #102544, #241044);
    border: 3px solid #FFD700;
    border-radius: 25px;
    padding: 45px 20px;
    max-width: 650px;
    margin: auto;
    box-shadow: 0 0 30px #00E5FF;
}}
h1 {{
    color: #FFD700;
    font-size: 48px;
}}
h2 {{
    color: #00E5FF;
}}
p {{
    font-size: 20px;
    line-height: 1.8;
    white-space: pre-line;
}}
</style>
</head>
<body>
<div class="card">
<h1>🎆 2027 🎆</h1>
<h2>HAPPY NEW YEAR!</h2>
<p>Dear {receiver},</p>
<p>{message}</p>
<h2>✨ Best Wishes ✨</h2>
<p>From: {sender}</p>
</div>
</body>
</html>
"""

    path = filedialog.asksaveasfilename(
        defaultextension=".html",
        filetypes=[("HTML File", "*.html")],
        initialfile="New_Year_Greeting_2027.html"
    )

    if path:
        with open(path, "w", encoding="utf-8") as file:
            file.write(content)

        messagebox.showinfo(
            "Success",
            "Your New Year greeting card has been saved!"
        )

def change_theme():
    root.configure(bg=theme_var.get())

title = tk.Label(
    root,
    text="NEW YEAR AI CELEBRATION",
    font=("Arial", 25, "bold"),
    fg="#FFD700",
    bg="#07152B"
)
title.pack(pady=15)

year = tk.Label(
    root,
    text="2027",
    font=("Arial", 55, "bold"),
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
    text="🎨 SELECT THEME",
    font=("Arial", 13, "bold"),
    fg="white",
    bg="#07152B"
).pack(pady=5)

theme_var = tk.StringVar(value="#07152B")

tk.OptionMenu(
    root, theme_var,
    "#07152B", "#241044", "#082B25",
    command=lambda value: change_theme()
).pack()

tk.Label(
    root,
    text="🎁 NEW YEAR GREETING CARD",
    font=("Arial", 18, "bold"),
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
).pack(pady=8)

card_result = tk.Label(
    root,
    text="Your greeting will appear here!",
    font=("Arial", 12, "bold"),
    fg="#00FFCC",
    bg="#102544",
    padx=20,
    pady=12,
    wraplength=750
)
card_result.pack(pady=8)

tk.Button(
    root,
    text="SAVE GREETING CARD 💾",
    font=("Arial", 12, "bold"),
    bg="#008B8B",
    fg="white",
    command=save_card
).pack(pady=8)

status = tk.Label(
    root,
    text="Create your special New Year memory!",
    fg="#FFD700",
    bg="#07152B"
)
status.pack(pady=5)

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
    text="NEW MOTIVATION 💡",
    bg="#007BFF",
    fg="white",
    command=generate_quote
).pack(pady=5)

countdown()
root.mainloop()
