import tkinter as tk
from tkinter import messagebox

def check_number():
    try:
        num = float(entry.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")
        return

    if num < 0:
        result_label.config(text="Result: Negative Number")
    elif num > 0:
        result_label.config(text="Result: Positive Number")
    else:
        result_label.config(text="Result: Zero")

# GUI Window
root = tk.Tk()
root.title("Positive / Negative Checker")
root.geometry("300x250")
root.config(bg="#eef2f3")

title = tk.Label(root, text="Positive / Negative Checker", 
                 font=("Arial", 14, "bold"), bg="#eef2f3")
title.pack(pady=15)

tk.Label(root, text="Enter a number:", bg="#eef2f3").pack()
entry = tk.Entry(root, width=20)
entry.pack(pady=5)

# Check Button
tk.Button(root, text="Check", width=12, command=check_number).pack(pady=10)

# Result Label
result_label = tk.Label(root, text="Result: ", font=("Arial", 12), bg="#eef2f3")
result_label.pack(pady=10)

root.mainloop()
