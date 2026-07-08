import tkinter as tk
import math
import os
import sys
import ctypes

# Set Windows App ID FIRST
myappid = "inca.calculator.1.0"
ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# Create the window
root = tk.Tk()

# Set the window icon
icon = tk.PhotoImage(file=resource_path("origami.png"))
root.iconphoto(True, icon)

root.title("Calculator")
root.geometry("400x600")
root.configure(bg="#746CDD")
root.resizable(False, False)

# Create the display
display = tk.Entry(
    root,
    font=("Arial", 24),
    justify="right",
    bd=5,
    relief="sunken"
)

# Place the display
display.pack(
    padx=10,
    pady=20,
    fill="x"
)

button_frame = tk.Frame(root, bg="#EE3DAA")
button_frame.pack(fill="both", expand=True, padx=10, pady=10)


def calculate():
    try:
        expression = display.get()
        result = eval(expression)
        display.delete(0, tk.END)
        display.insert(tk.END, result)
    except:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")

def clear_display():
    display.delete(0, tk.END)

def backspace():
    current_text = display.get()
    new_text = current_text[:-1]
    display.delete(0, tk.END)
    display.insert(tk.END,new_text)

def sqrt():
    try:
        num = display.get()
        num = float(num)
        result = math.sqrt(num)
        display.delete(0,tk.END)
        display.insert(tk.END,result)
    except:
        display.delete(0,tk.END)
        display.insert(tk.END,"ERROR")


def button_click(value):
    display.insert(tk.END, value)

btn_sqrt = tk.Button(
    button_frame,
    text="√",
    font=("Arial", 20),
    width=5,
    height=2,
    command=sqrt
)

btn_sqrt.grid(row=4, column=2, padx=5, pady=5)

btn7 = tk.Button(
    button_frame,
    text="7",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("7")
)

btn7.grid(row=0, column=0, padx=5, pady=5)


btn8 = tk.Button(
    button_frame,
    text="8",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("8")
)

btn8.grid(row=0, column=1, padx=5, pady=5)

btn9 = tk.Button(
    button_frame,
    text="9",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("9")
)

btn9.grid(row=0, column=2, padx=5, pady=5)

btn_div = tk.Button(
    button_frame,
    text="/  ",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("/")
)

btn_div.grid(row=0, column=3, padx=5, pady=5)

btn4 = tk.Button(
    button_frame,
    text="4",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("4")
)

btn4.grid(row=1, column=0, padx=5, pady=5)

btn5 = tk.Button(
    button_frame,
    text="5",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("5")
)

btn5.grid(row=1, column=1, padx=5, pady=5)

btn6 = tk.Button(
    button_frame,
    text="6",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("6")
)

btn6.grid(row=1, column=2, padx=5, pady=5)

btn_mul = tk.Button(
    button_frame,
    text="*  ",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("*")
)

btn_mul.grid(row=1, column=3, padx=5, pady=5)

btn1 = tk.Button(
    button_frame,
    text="1",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("1")
)

btn1.grid(row=2, column=0, padx=5, pady=5)

btn2 = tk.Button(
    button_frame,
    text="2",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("2")
)

btn2.grid(row=2, column=1, padx=5, pady=5)

btn3 = tk.Button(
    button_frame,
    text="3",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("3")
)

btn3.grid(row=2, column=2, padx=5, pady=5)

btn_sub = tk.Button(
    button_frame,
    text="-  ",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("-")
)

btn_sub.grid(row=2, column=3, padx=5, pady=5)

btn_del = tk.Button(
    button_frame,
    text="C",
    font=("Arial", 20),
    width=5,
    height=2,
    command=clear_display
)

btn_del.grid(row=3, column=0, padx=5, pady=5)

btn_bak = tk.Button(
    button_frame,
    text="⌫",
    font=("Arial", 20),
    width=5,
    height=2,
    command=backspace
)

btn_bak.grid(row=4, column=3, padx=5, pady=5)

btn0 = tk.Button(
    button_frame,
    text="0",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("0")
)

btn0.grid(row=3, column=1, padx=5, pady=5)

btn_eql = tk.Button(
    button_frame,
    text="=",
    font=("Arial", 20),
    width=5,
    height=2,
    command=calculate
)

btn_eql.grid(row=3, column=2, padx=5, pady=5)


btn_dot = tk.Button(
    button_frame,
    text=".",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click(".")
)

btn_dot.grid(row=4, column=0, padx=5, pady=5)

btn_add = tk.Button(
    button_frame,
    text="+  ",
    font=("Arial", 20),
    width=5,
    height=2,
    command=lambda: button_click("+")
)

btn_add.grid(row=3, column=3, padx=5, pady=5)

# Start the application
root.mainloop()