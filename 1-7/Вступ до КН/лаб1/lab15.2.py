import tkinter as tk

def action1():
    y = var.get()
    if y == 1:
        lab1.config(image=img1)
    elif y == 2:
        lab1.config(image=img2)
    elif y == 3:
        lab1.config(image=img3)

win = tk.Tk()
win.title("Фонове зображення")

from PIL import Image, ImageTk

img1 = ImageTk.PhotoImage(Image.open("img1.jpg"))
img2 = ImageTk.PhotoImage(Image.open("img2.jpg"))
img3 = ImageTk.PhotoImage(Image.open("img3.jpg"))

var = tk.IntVar()
var.set(1)

lab1 = tk.Label(text="Label", image=img1, compound="center", fg="white")

radio1 = tk.Radiobutton(text="Зображення 1", value=1, variable=var, command=action1)
radio2 = tk.Radiobutton(text="Зображення 2", value=2, variable=var, command=action1)
radio3 = tk.Radiobutton(text="Зображення 3", value=3, variable=var, command=action1)

lab1.grid(row=0, column=0, rowspan=3)
radio1.grid(row=0, column=1)
radio2.grid(row=1, column=1)
radio3.grid(row=2, column=1)

win.mainloop()