import tkinter as tk
from tkinter import messagebox

def calculate(operation):
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers.")
        return

    try:
        if operation == "add":
            result = num1 + num2
        elif operation == "sub":
            result = num1 - num2
        elif operation == "mul":
            result = num1 * num2
        elif operation == "div":
            result = num1 / num2
        
        result_label.config(text=f"Result: {result}")

    except ZeroDivisionError:
        messagebox.showerror("Math Error", "Division by zero is not allowed.")

def exit_app():
    root.destroy()


# ---------- GUI DESIGN ----------
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x300")
root.config(bg="#f5f5f5")

title = tk.Label(root, text="Simple Calculator", font=("Arial", 16, "bold"), bg="#f5f5f5")
title.pack(pady=10)

# Number Inputs
tk.Label(root, text="Enter first number:", bg="#f5f5f5").pack()
entry1 = tk.Entry(root)
entry1.pack(pady=5)

tk.Label(root, text="Enter second number:", bg="#f5f5f5").pack()
entry2 = tk.Entry(root)
entry2.pack(pady=5)

# Buttons Frame
frame = tk.Frame(root, bg="#f5f5f5")
frame.pack(pady=10)

tk.Button(frame, text="Addition", width=12, command=lambda: calculate("add")).grid(row=0, column=0, padx=5, pady=5)
tk.Button(frame, text="Subtraction", width=12, command=lambda: calculate("sub")).grid(row=0, column=1, padx=5, pady=5)
tk.Button(frame, text="Multiplication", width=12, command=lambda: calculate("mul")).grid(row=1, column=0, padx=5, pady=5)
tk.Button(frame, text="Division", width=12, command=lambda: calculate("div")).grid(row=1, column=1, padx=5, pady=5)

# Result Label
result_label = tk.Label(root, text="Result: ", font=("Arial", 12), bg="#f5f5f5")
result_label.pack(pady=10)

# Exit Button
tk.Button(root, text="Exit", command=exit_app, bg="red", fg="white", width=10).pack(pady=10)

root.mainloop()
