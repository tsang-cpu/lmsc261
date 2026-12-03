import random
import time
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image


goal = random.randint(3, 10)
started = None
timer_update_id = None
background_source = None
background_image = None
background_size = None

root = ctk.CTk()
root.title("Timer")
root.geometry("400x400")

background_label = ctk.CTkLabel(root, text="", corner_radius=0)
background_label.place(x=0, y=0, relwidth=1, relheight=1)
background_label.lower()

message_label = ctk.CTkLabel(
    root,
    text=f"Get as close to {goal} seconds as possible!",
)
message_label.pack()

timer_label = ctk.CTkLabel(root, text="0.00 seconds")


def display_background(size):
    global background_image, background_size

    if background_source is None:
        return

    if size[0] <= 0 or size[1] <= 0 or size == background_size:
        return

    resized = background_source.resize(size, Image.Resampling.LANCZOS)
    background_image = ctk.CTkImage(
        light_image=resized,
        dark_image=resized,
        size=size,
    )
    background_label.configure(image=background_image)
    background_size = size


def resize_background(event):
    if event.widget is root:
        display_background((event.width, event.height))


def choose_background():
    global background_source, background_size

    image_path = filedialog.askopenfilename(
        title="Choose a background image",
        filetypes=[
            ("Image files", "*.png *.jpg *.jpeg *.gif *.bmp *.webp"),
            ("All files", "*.*"),
        ],
    )
    if not image_path:
        return

    try:
        with Image.open(image_path) as image:
            background_source = image.copy()
    except (OSError, ValueError) as error:
        messagebox.showerror("Unable to load image", str(error), parent=root)
        return

    background_size = None
    display_background((root.winfo_width(), root.winfo_height()))


def update_timer_display():
    global timer_update_id

    if started is None:
        return

    elapsed = time.perf_counter() - started
    if elapsed >= 2:
        timer_label.pack_forget()
        timer_update_id = None
        return

    timer_label.configure(text=f"{elapsed:.2f} seconds")
    timer_update_id = root.after(50, update_timer_display)

def toggle_timer():
    global goal, started, timer_update_id

    if started is None:
        started = time.perf_counter()
        timer_label.configure(text="0.00 seconds")
        timer_label.pack()
        update_timer_display()
        toggle_button.configure(text="Stop")
    else:
        elapsed = time.perf_counter() - started
        started = None
        if timer_update_id is not None:
            root.after_cancel(timer_update_id)
            timer_update_id = None
        timer_label.pack_forget()
        difference = abs(elapsed - goal)
        if difference == 0:
            message_label.configure(
                text=(
                    f"Your time: {elapsed:.2f} seconds\n"
                    f"Perfect timing!"
                )
            )
        elif difference <= 1:
            message_label.configure(
                text=(
                    f"Your time: {elapsed:.2f} seconds\n"
                    f"You were {difference:.2f} seconds away!\n"
                )
            )
        else:
            message_label.configure(
                text=(
                    f"Your time: {elapsed:.2f} seconds\n"
                    f"You were {difference:.2f} seconds away!\n"
                )
            )
        toggle_button.pack_forget()
        try_again_button.pack()


def try_again():
    global goal, started

    goal = random.randint(1, 10)
    started = None
    message_label.configure(
        text=f"Get as close to {goal} seconds as possible!"
    )
    toggle_button.configure(text="Start")
    try_again_button.pack_forget()
    toggle_button.pack()


background_button = ctk.CTkButton(
    root,
    text="Upload Background",
    command=choose_background,
)
background_button.pack()
root.bind("<Configure>", resize_background)

toggle_button = ctk.CTkButton(
    root,
    text="Start",
    command=toggle_timer,
)
toggle_button.pack()

try_again_button = ctk.CTkButton(
    root,
    text="Try Again",
    command=try_again,
)

root.mainloop()


