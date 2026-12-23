import os
import tkinter as tk
from PIL import Image, ImageDraw
import core
# === ГЛОБАЛЬНІ ЗМІННІ ===
TRAIN_COUNT = 1
tmp_count = 0

image = Image.new("L", (280, 280), "white")

root = tk.Tk()
root.title("Digit Recognizer")
canvas = tk.Canvas(root, width=280, height=280, bg="white")
canvas.pack()

draw = ImageDraw.Draw(image)
status_label = tk.Label(root, text="Done")
status_label.pack()
train_count_entry = tk.Entry(root)
train_count_entry.insert(0, str(TRAIN_COUNT))
train_count_entry.pack()

number_entry = tk.Entry(root)
number_entry.pack()

train_mnist = tk.Button(root, text="Train MNIST")
train_mnist.pack()

mode_btn = tk.Button(root, text="TRAIN")
mode_btn.pack()

ok_btn = tk.Button(root, text="OK")
ok_btn.pack()

clear_btn = tk.Button(root, text="Clear")
clear_btn.pack()

quit_btn = tk.Button(root, text="Quit")
quit_btn.pack()

def paint(event):
    x, y = event.x, event.y
    r = 8
    canvas.create_oval(x-r, y-r, x+r, y+r, fill="black", outline="black")
    draw.ellipse((x-r, y-r, x+r, y+r), fill="black")

def clear_canvas():
    canvas.delete("all")
    draw.rectangle((0, 0, 280, 280), fill="white")
    number_entry.delete(0, tk.END)

def toggle_mode():
    if core.mode == "predict":
        if os.path.exists(core.MODEL_PATH):
            os.remove(core.MODEL_PATH)
        core.mode = "train"
    else:
        core.mode = "predict"

    mode_btn.config(text=core.mode.upper())
    clear_canvas()

def process_image_listener():
    global tmp_count, TRAIN_COUNT

    img = image.resize((28, 28))

    if core.mode == "train":
        TRAIN_COUNT = int(train_count_entry.get())
        tmp_count += 1
        status_label.config(text=f"{tmp_count}/{TRAIN_COUNT}")

        number_value = int(number_entry.get())
        core.train(img, number_value, TRAIN_COUNT)

        if tmp_count >= TRAIN_COUNT:
            status_label.config(text="Done")
            toggle_mode()

    else:
        tmp_count = 0
        result = core.predict(img)
        number_entry.delete(0, tk.END)
        number_entry.insert(0, str(result))

    canvas.delete("all")
    draw.rectangle((0, 0, 280, 280), fill="white")

def train_mnist_listener():
    core.mnist()

train_mnist.config(command=train_mnist_listener)
canvas.bind("<B1-Motion>", paint)
mode_btn.config(command=toggle_mode)
ok_btn.config(command=process_image_listener)
clear_btn.config(command=clear_canvas)
quit_btn.config(command=root.destroy)
root.mainloop()
