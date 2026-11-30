import tkinter as tk

def action1():
    s = entry1.get().split()
    a = abs(int(s[0]))
    b = abs(int(s[1]))

    while b != 0:
        a, b = b, a % b

    entry2.delete(0, tk.END)
    entry2.insert(0, str(a))


win = tk.Tk()
win.title("НСД")

lab1 = tk.Label(width=50, text="Введіть два числа через пробіл")
entry1 = tk.Entry()
button1 = tk.Button(master=win, text="Обчислити", command=action1)
lab2 = tk.Label(width=50, text="Найбільший спільний дільник")
entry2 = tk.Entry()

lab1.pack()
entry1.pack()
button1.pack()
lab2.pack()
entry2.pack()

win.mainloop()