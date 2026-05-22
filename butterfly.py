o
import tkinter 
as tk
from time import strftime

root = tk.Tk()

root.title("ButterflyOS")
root.geometry("360x720")
root.configure(bg="#0d0d0d")

# fullscreen
root.attributes("-fullscreen", True)

# ======================
# STATUS BAR
# ======================

time_label = tk.Label(
    root,
    font=("Helvetica", 14),
    fg="white",
    bg="#0d0d0d"
)

time_label.place(x=20, y=10)

def update_time():
    time_string = strftime("%H:%M")
    time_label.config(text=time_string)
    time_label.after(1000, update_time)

update_time()

battery = tk.Label(
    root,
    text="100%",
    font=("Helvetica", 12),
    fg="white",
    bg="#0d0d0d"
)

battery.place(x=300, y=12)

# ======================
# LOGO
# ======================

logo = tk.Label(
    root,
    text="🦋",
    font=("Helvetica", 72),
    fg="white",
    bg="#0d0d0d"
)

logo.place(relx=0.5, y=120, anchor="center")

title = tk.Label(
    root,
    text="ButterflyOS",
    font=("Helvetica", 28, "bold"),
    fg="white",
    bg="#0d0d0d"
)

title.place(relx=0.5, y=220, anchor="center")

subtitle = tk.Label(
    root,
    text="minimal mobile experience",
    font=("Helvetica", 12),
    fg="#888888",
    bg="#0d0d0d"
)

subtitle.place(relx=0.5, y=255, anchor="center")

# ======================
# APPS
# ======================

apps = [
    ("Music", 60),
    ("Settings", 150),
    ("Store", 240)
]

for name, x in apps:

    btn = tk.Button(
        root,
        text=name,
        bg="#1c1c1c",
        fg="white",
        activebackground="#2a2a2a",
        activeforeground="white",
        relief="flat",
        font=("Helvetica", 12),
        width=8,
        height=4
    )

    btn.place(x=x, y=350)

# ======================
# DOCK
# ======================

dock = tk.Frame(
    root,
    bg="#161616",
    width=300,
    height=70
)

dock.place(relx=0.5, y=640, anchor="center")

home = tk.Button(
    dock,
    text="⌂",
    font=("Helvetica", 18),
    bg="#161616",
    fg="white",
    relief="flat"
)

home.place(x=40, y=12)

search = tk.Button(
    dock,
    text="◎",
    font=("Helvetica", 18),
    bg="#161616",
    fg="white",
    relief="flat"
)

search.place(x=130, y=12)

focus = tk.Button(
    dock,
    text="☾",
    font=("Helvetica", 18),
    bg="#161616",
    fg="white",
    relief="flat"
)

focus.place(x=220, y=12)

root.mainloop()






