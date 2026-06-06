import tkinter as tk


def button_click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))


def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


def clear():
    entry.delete(0, tk.END)


root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")
root.resizable(False, False)


entry = tk.Entry(root, font=("Arial", 20), justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")


buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]


for r, row in enumerate(buttons, start=1):
    for c, text in enumerate(row):
        if text == '=':
            btn = tk.Button(root, text=text, font=("Arial", 18),
                            command=calculate)
        else:
            btn = tk.Button(root, text=text, font=("Arial", 18),
                            command=lambda t=text: button_click(t))

        btn.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")


clear_btn = tk.Button(root, text="C", font=("Arial", 18),
                      command=clear)
clear_btn.grid(row=5, column=0, columnspan=4,
               padx=5, pady=5, sticky="nsew")

for i in range(6):
    root.grid_rowconfigure(i, weight=1)

for i in range(4):
    root.grid_columnconfigure(i, weight=1)

root.mainloop()