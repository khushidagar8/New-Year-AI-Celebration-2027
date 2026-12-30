
import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime
import random
import math
import time
import html

# =====================================
# NEW YEAR AI CELEBRATION 2027
# =====================================

root = tk.Tk()
root.title("NEW YEAR AI CELEBRATION 2027")
root.geometry("1000x720")
root.configure(bg="#050816")
root.resizable(False, False)

BG = "#050816"
GOLD = "#FFD700"
CYAN = "#00E5FF"

colors = [
    "#FFD700", "#FF1744", "#00E5FF",
    "#E040FB", "#76FF03", "#FF9100",
    "#FFFFFF", "#FF4081"
]

particles = []
confetti = []
stars = []

running = False
next_firework = 0
current_theme = 0
greeting_count = 0
quotes_count = 0
goals = []

quotes = [
    "Dream big and achieve bigger!",
    "Every day is a new opportunity!",
    "Believe in yourself and keep growing!",
    "Your hard work will create your future!",
    "Small steps lead to big achievements!",
    "Never stop learning and exploring!",
    "Make your dreams your reality!"
]

themes = [
    ("#050816", "#FFD700", "#00E5FF"),
    ("#160B2E", "#E040FB", "#FFD700"),
    ("#061F1B", "#76FF03", "#00E5FF"),
    ("#101820", "#FF9100", "#FFFFFF")
]

# =====================================
# BACKGROUND
# =====================================

canvas = tk.Canvas(
    root,
    width=1000,
    height=720,
    bg=BG,
    highlightthickness=0
)
canvas.place(x=0, y=0)

for i in range(65):
    x = random.randint(10, 990)
    y = random.randint(10, 710)

    star = canvas.create_oval(
        x, y, x + 3, y + 3,
        fill="#FFFFFF",
        outline=""
    )
    stars.append(star)

# =====================================
# TITLE
# =====================================

title = canvas.create_text(
    500, 45,
    text="GRAND NEW YEAR CELEBRATION",
    fill=CYAN,
    font=("Arial", 25, "bold")
)

canvas.create_text(
    500, 130,
    text="2027",
    fill=GOLD,
    font=("Arial", 95, "bold")
)

canvas.create_text(
    500, 205,
    text="NEW DREAMS  |  NEW HOPES  |  NEW BEGINNINGS",
    fill="white",
    font=("Arial", 13, "bold")
)

# =====================================
# COUNTDOWN
# =====================================

timer = tk.Label(
    root,
    text="Loading countdown...",
    font=("Arial", 18, "bold"),
    fg=CYAN,
    bg="#102544",
    padx=20,
    pady=12
)
canvas.create_window(500, 270, window=timer)

def update_countdown():

    target = datetime(2027, 1, 1, 0, 0, 0)
    difference = target - datetime.now()

    if difference.total_seconds() <= 0:
        timer.config(
            text="🎉 HAPPY NEW YEAR 2027! 🎉"
        )
    else:
        days = difference.days
        hours, remainder = divmod(
            difference.seconds, 3600
        )
        minutes, seconds = divmod(
            remainder, 60
        )

        timer.config(
            text=f"{days} DAYS  |  "
                 f"{hours:02d} HOURS  |  "
                 f"{minutes:02d} MIN  |  "
                 f"{seconds:02d} SEC"
        )

    root.after(1000, update_countdown)

# =====================================
# FIREWORK PARTICLES
# =====================================

def create_firework():

    x = random.randint(100, 900)
    y = random.randint(100, 390)

    color = random.choice(colors)

    for i in range(55):

        angle = math.radians(
            random.randint(0, 359)
        )

        speed = random.uniform(2, 6)

        vx = math.cos(angle) * speed
        vy = math.sin(angle) * speed

        particle = canvas.create_oval(
            x, y, x + 5, y + 5,
            fill=color,
            outline=""
        )

        particles.append([
            particle, vx, vy,
            random.randint(35, 65)
        ])

# =====================================
# CONFETTI
# =====================================

def create_confetti():

    x = random.randint(20, 980)
    y = random.randint(-20, 100)

    color = random.choice(colors)

    piece = canvas.create_rectangle(
        x, y, x + 7, y + 12,
        fill=color,
        outline=""
    )

    confetti.append([
        piece,
        random.uniform(-1, 1),
        random.uniform(2, 5),
        random.randint(80, 150)
    ])

# =====================================
# ANIMATION ENGINE
# =====================================

def animate():

    global next_firework

    if not running:
        return

    now = time.monotonic()

    if now >= next_firework:

        create_firework()
        next_firework = now + random.uniform(
            0.5, 1.1
        )

    if random.random() < 0.35:
        create_confetti()

    for p in particles[:]:

        item, vx, vy, life = p

        canvas.move(item, vx, vy)
        p[2] += 0.08
        p[3] -= 1

        if p[3] <= 0:
            canvas.delete(item)
            particles.remove(p)

    for c in confetti[:]:

        item, vx, vy, life = c

        canvas.move(item, vx, vy)
        c[3] -= 1

        if c[3] <= 0:
            canvas.delete(item)
            confetti.remove(c)

    if len(particles) > 900:
        for p in particles[:100]:
            canvas.delete(p[0])
            particles.remove(p)

    if len(confetti) > 250:
        for c in confetti[:50]:
            canvas.delete(c[0])
            confetti.remove(c)

    root.after(30, animate)

# =====================================
# PARTY CONTROLS
# =====================================

status = tk.Label(
    root,
    text="✨ READY FOR THE GRAND CELEBRATION ✨",
    font=("Arial", 12, "bold"),
    fg=GOLD,
    bg=BG
)
canvas.create_window(500, 340, window=status)

def start_party():

    global running, next_firework

    if running:
        return

    running = True
    next_firework = 0

    status.config(
        text="🎆 FIREWORKS AND CONFETTI ACTIVATED!"
    )

    animate()

def stop_party():

    global running

    running = False

    status.config(
        text="CELEBRATION PAUSED"
    )

def clear_effects():

    global running

    running = False

    for p in particles[:]:
        canvas.delete(p[0])

    for c in confetti[:]:
        canvas.delete(c[0])

    particles.clear()
    confetti.clear()

    status.config(
        text="✨ READY FOR ANOTHER CELEBRATION ✨"
    )

# =====================================
# MOTIVATIONAL QUOTES
# =====================================

def show_quote():

    global quotes_count

    quotes_count += 1

    quote = random.choice(quotes)

    messagebox.showinfo(
        "Daily Motivation",
        "✨ YOUR NEW YEAR MOTIVATION ✨\n\n"
        + quote
    )

# =====================================
# PERSONALIZED GREETING
# =====================================

def create_greeting():

    global greeting_count

    window = tk.Toplevel(root)
    window.title("New Year Greeting")
    window.geometry("430x350")
    window.configure(bg="#102544")

    tk.Label(
        window,
        text="🎁 CREATE YOUR GREETING",
        font=("Arial", 17, "bold"),
        fg=GOLD,
        bg="#102544"
    ).pack(pady=20)

    tk.Label(
        window,
        text="Your Name",
        fg="white",
        bg="#102544"
    ).pack()

    sender = tk.Entry(
        window,
        font=("Arial", 12),
        justify="center"
    )
    sender.pack(pady=5)

    tk.Label(
        window,
        text="Receiver Name",
        fg="white",
        bg="#102544"
    ).pack()

    receiver = tk.Entry(
        window,
        font=("Arial", 12),
        justify="center"
    )
    receiver.pack(pady=5)

    def generate():

        global greeting_count

        s = sender.get().strip()
        r = receiver.get().strip()

        if not s or not r:
            messagebox.showwarning(
                "Missing Details",
                "Please enter both names!",
                parent=window
            )
            return

        greeting_count += 1

        wish = (
            f"Dear {r},\n\n"
            "Wishing you a wonderful New Year 2027!\n\n"
            "May this year bring happiness, success,\n"
            "new opportunities and beautiful memories.\n\n"
            "Keep dreaming and keep achieving!\n\n"
            f"Best Wishes,\n{s}"
        )

        result.config(text=wish)

    tk.Button(
        window,
        text="GENERATE GREETING ✨",
        bg="#7C4DFF",
        fg="white",
        font=("Arial", 11, "bold"),
        command=generate
    ).pack(pady=12)

    result = tk.Label(
        window,
        text="Your greeting will appear here!",
        fg=CYAN,
        bg="#102544",
        font=("Arial", 11),
        justify="center",
        wraplength=380
    )
    result.pack(pady=10)

# =====================================
# SAVE GREETING AS HTML
# =====================================

def save_greeting():

    window = tk.Toplevel(root)
    window.title("Save Greeting Card")
    window.geometry("350x230")
    window.configure(bg="#102544")

    tk.Label(
        window,
        text="CREATE YOUR DIGITAL CARD",
        font=("Arial", 14, "bold"),
        fg=GOLD,
        bg="#102544"
    ).pack(pady=15)

    sender = tk.Entry(
        window,
        font=("Arial", 12),
        justify="center"
    )
    sender.pack(pady=8)
    sender.insert(0, "Your Name")

    receiver = tk.Entry(
        window,
        font=("Arial", 12),
        justify="center"
    )
    receiver.pack(pady=8)
    receiver.insert(0, "Receiver Name")

    def save():

        s = sender.get().strip()
        r = receiver.get().strip()

        if not s or not r:
            messagebox.showwarning(
                "Warning",
                "Enter both names!",
                parent=window
            )
            return

        safe_s = html.escape(s)
        safe_r = html.escape(r)

        content = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Happy New Year 2027</title>
<style>
body {{
background:#050816;
color:white;
font-family:Arial;
text-align:center;
padding:60px 15px;
}}
.card {{
max-width:650px;
margin:auto;
padding:45px 20px;
border:3px solid gold;
border-radius:25px;
background:linear-gradient(135deg,#102544,#241044);
box-shadow:0 0 35px #00E5FF;
}}
h1 {{font-size:65px;color:#FFD700;}}
h2 {{color:#00E5FF;}}
p {{font-size:20px;line-height:1.8;}}
</style>
</head>
<body>
<div class="card">
<h1>2027</h1>
<h2>🎆 HAPPY NEW YEAR 🎆</h2>
<p>Dear {safe_r},</p>
<p>May your year be full of happiness,
success and wonderful opportunities.</p>
<p>Keep dreaming and keep achieving!</p>
<h2>Best Wishes</h2>
<p>{safe_s}</p>
</div>
</body>
</html>
"""

        path = filedialog.asksaveasfilename(
            parent=window,
            defaultextension=".html",
            initialfile="New_Year_Greeting_2027.html",
            filetypes=[("HTML Files", "*.html")]
        )

        if path:
            with open(
                path, "w", encoding="utf-8"
            ) as file:
                file.write(content)

            messagebox.showinfo(
                "Success",
                "Greeting card saved successfully!",
                parent=window
            )

            window.destroy()

    tk.Button(
        window,
        text="SAVE DIGITAL CARD 💾",
        bg="#008B8B",
        fg="white",
        font=("Arial", 11, "bold"),
        command=save
    ).pack(pady=10)

# =====================================
# GOALS MANAGER
# =====================================

def open_goals():

    window = tk.Toplevel(root)
    window.title("My New Year Goals")
    window.geometry("450x430")
    window.configure(bg="#102544")

    tk.Label(
        window,
        text="🎯 MY NEW YEAR GOALS",
        font=("Arial", 18, "bold"),
        fg=GOLD,
        bg="#102544"
    ).pack(pady=15)

    entry = tk.Entry(
        window,
        font=("Arial", 12),
        width=30,
        justify="center"
    )
    entry.pack(pady=10)

    listing = tk.Listbox(
        window,
        width=40,
        height=10,
        bg="#07152B",
        fg="white",
        font=("Arial", 11)
    )
    listing.pack(pady=10)

    for goal in goals:
        listing.insert(tk.END, "★ " + goal)

    def add_goal():

        goal = entry.get().strip()

        if goal:
            goals.append(goal)
            listing.insert(tk.END, "★ " + goal)
            entry.delete(0, tk.END)

    def delete_goal():

        selection = listing.curselection()

        if selection:
            index = selection[0]
            listing.delete(index)
            goals.pop(index)

    buttons = tk.Frame(
        window,
        bg="#102544"
    )
    buttons.pack(pady=8)

    tk.Button(
        buttons,
        text="ADD GOAL +",
        bg="#007BFF",
        fg="white",
        command=add_goal
    ).pack(side="left", padx=5)

    tk.Button(
        buttons,
        text="DELETE SELECTED",
        bg="#D32F2F",
        fg="white",
        command=delete_goal
    ).pack(side="left", padx=5)

# =====================================
# THEME CHANGER
# =====================================

def change_theme():

    global current_theme, BG, GOLD, CYAN

    current_theme = (current_theme + 1) % len(themes)

    BG, GOLD, CYAN = themes[current_theme]

    canvas.configure(bg=BG)
    root.configure(bg=BG)

    canvas.itemconfig(title, fill=CYAN)

    canvas.itemconfig(
        2,
        fill=GOLD
    )

    status.configure(
        bg=BG,
        fg=GOLD
    )

    theme_button.configure(
        bg=CYAN,
        fg=BG
    )

# =====================================
# BUTTONS
# =====================================

def make_button(text, command, color):

    return tk.Button(
        root,
        text=text,
        command=command,
        font=("Arial", 11, "bold"),
        bg=color,
        fg="white",
        activeforeground="white",
        padx=10,
        pady=9,
        cursor="hand2"
    )

button_specs = [
    ("🎆 START PARTY", start_party, "#7C4DFF"),
    ("⏸ STOP PARTY", stop_party, "#D32F2F"),
    ("🧹 CLEAR EFFECTS", clear_effects, "#455A64"),
    ("🎁 NEW YEAR WISH", create_greeting, "#008B8B"),
    ("💾 SAVE GREETING", save_greeting, "#00695C"),
    ("🎯 MY GOALS", open_goals, "#1565C0"),
    ("💡 MOTIVATION", show_quote, "#AD1457")
]

for index, (text, command, color) in enumerate(button_specs):

    button = make_button(text, command, color)

    row = index // 4
    column = index % 4

    canvas.create_window(
        145 + column * 235,
        435 + row * 65,
        window=button,
        width=205
    )

theme_button = make_button(
    "🎨 CHANGE THEME",
    change_theme,
    CYAN
)

canvas.create_window(
    380, 585,
    window=theme_button,
    width=220
)

exit_button = make_button(
    "EXIT APPLICATION",
    root.destroy,
    "#B71C1C"
)

canvas.create_window(
    620, 585,
    window=exit_button,
    width=220
)

canvas.create_text(
    500, 665,
    text="Designed with Python | New Year AI Celebration 2027",
    fill="#8899AA",
    font=("Arial", 10)
)

# =====================================
# START APPLICATION
# =====================================

update_countdown()

root.mainloop()
