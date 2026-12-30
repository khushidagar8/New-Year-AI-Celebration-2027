
import tkinter as tk
import random

root = tk.Tk()
root.title("NEW YEAR AI CELEBRATION 2027")
root.geometry("1000x650")
root.configure(bg="#07152B")
root.resizable(False, False)

title = tk.Label(
    root,
    text="WELCOME TO",
    font=("Arial", 22, "bold"),
    fg="#00E5FF",
    bg="#07152B"
)
title.pack(pady=(80, 10))

year = tk.Label(
    root,
    text="2027",
    font=("Arial", 85, "bold"),
    fg="#FFD700",
    bg="#07152B"
)
year.pack(pady=10)

subtitle = tk.Label(
    root,
    text="NEW YEAR AI CELEBRATION",
    font=("Arial", 23, "bold"),
    fg="white",
    bg="#07152B"
)
subtitle.pack(pady=10)

message = tk.Label(
    root,
    text="A New Beginning • A New Journey • New Dreams",
    font=("Arial", 14),
    fg="#8BE9FD",
    bg="#07152B"
)
message.pack(pady=15)

start_button = tk.Button(
    root,
    text="START CELEBRATION 🎉",
    font=("Arial", 15, "bold"),
    bg="#007BFF",
    fg="white",
    activebackground="#00BFFF",
    cursor="hand2",
    padx=25,
    pady=12
)
start_button.pack(pady=35)

footer = tk.Label(
    root,
    text="Designed with Python | AI Inspired Experience",
    font=("Arial", 10),
    fg="#8899AA",
    bg="#07152B"
)
footer.pack(side="bottom", pady=20)

root.mainloop()
