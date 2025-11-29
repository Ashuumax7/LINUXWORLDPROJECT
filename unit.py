import tkinter as tk
from tkinter import ttk, messagebox

UNITS_TO_METERS = {
    "kilometer (km)": 1000.0,
    "meter (m)": 1.0,
    "centimeter (cm)": 0.01,
    "millimeter (mm)": 0.001,
    "micrometer (µm)": 1e-6,
    "mile (mi)": 1609.344,
    "yard (yd)": 0.9144,
    "foot (ft)": 0.3048,
    "inch (in)": 0.0254
}

class UnitConverterApp:
    def __init__(self, root):
        self.root = root
        root.title("Unit Converter — Length")
        root.resizable(False, False)
        padding = {"padx": 10, "pady": 8}

        main = ttk.Frame(root)
        main.grid(sticky="NSEW", **padding)

        ttk.Label(main, text="Unit Converter", font=("Segoe UI", 14, "bold")).grid(row=0, column=0, columnspan=4)

        # Input
        ttk.Label(main, text="Value:").grid(row=1, column=0, sticky="e")
        self.value_var = tk.StringVar()
        self.value_entry = ttk.Entry(main, textvariable=self.value_var, width=20)
        self.value_entry.grid(row=1, column=1, columnspan=3, sticky="w")
        self.value_entry.focus()

        # From / To
        ttk.Label(main, text="From:").grid(row=2, column=0, sticky="e")
        self.from_unit = ttk.Combobox(main, values=list(UNITS_TO_METERS.keys()), state="readonly", width=26)
        self.from_unit.grid(row=2, column=1, columnspan=3, sticky="w")
        self.from_unit.set("meter (m)")

        ttk.Label(main, text="To:").grid(row=3, column=0, sticky="e")
        self.to_unit = ttk.Combobox(main, values=list(UNITS_TO_METERS.keys()), state="readonly", width=26)
        self.to_unit.grid(row=3, column=1, columnspan=3, sticky="w")
        self.to_unit.set("kilometer (km)")

        # Buttons
        convert_btn = ttk.Button(main, text="Convert", command=self.convert)
        convert_btn.grid(row=4, column=0, **padding)

        swap_btn = ttk.Button(main, text="Swap ↔", command=self.swap_units)
        swap_btn.grid(row=4, column=1, **padding)

        clear_btn = ttk.Button(main, text="Clear", command=self.clear_all)
        clear_btn.grid(row=4, column=2, **padding)

        copy_btn = ttk.Button(main, text="Copy Result", command=self.copy_result)
        copy_btn.grid(row=4, column=3, **padding)

        # Result
        ttk.Label(main, text="Result:").grid(row=5, column=0, sticky="e")
        self.result_var = tk.StringVar()
        self.result_label = ttk.Label(main, textvariable=self.result_var, font=("Segoe UI", 11, "bold"))
        self.result_label.grid(row=5, column=1, columnspan=3, sticky="w")

        # Tip / status
        self.status = ttk.Label(main, text="Enter a number and press Convert (or Enter).", foreground="gray")
        self.status.grid(row=6, column=0, columnspan=4, pady=(6,0))

        # Bind Enter key
        root.bind("<Return>", lambda event: self.convert())

    def convert(self):
        val_str = self.value_var.get().strip()
        if val_str == "":
            messagebox.showwarning("Input required", "Please enter a value to convert.")
            return
        try:
            value = float(val_str)
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter a valid number (e.g. 12.5).")
            return

        from_u = self.from_unit.get()
        to_u = self.to_unit.get()
        if from_u not in UNITS_TO_METERS or to_u not in UNITS_TO_METERS:
            messagebox.showerror("Unit error", "Please select both units from the dropdown.")
            return

        # convert: value_in_meters = value * factor_from; result = value_in_meters / factor_to
        meters = value * UNITS_TO_METERS[from_u]
        result = meters / UNITS_TO_METERS[to_u]

        # Nicely format (avoid long floats)
        if abs(result) >= 1e-3 and abs(result) < 1e6:
            result_text = f"{result:.6g}"  # up to 6 significant digits
        else:
            result_text = f"{result:.6e}"  # scientific notation for tiny/huge numbers

        self.result_var.set(f"{result_text}  ({to_u})")
        self.status.config(text=f"Converted {value} {from_u} → {result_text} {to_u}", foreground="green")

    def swap_units(self):
        a = self.from_unit.get()
        b = self.to_unit.get()
        self.from_unit.set(b)
        self.to_unit.set(a)
        # if a numeric value exists, try converting immediately
        if self.value_var.get().strip() != "":
            self.convert()

    def clear_all(self):
        self.value_var.set("")
        self.result_var.set("")
        self.status.config(text="Cleared. Enter a number and press Convert.", foreground="gray")
        self.value_entry.focus()

    def copy_result(self):
        res = self.result_var.get()
        if not res:
            messagebox.showinfo("Nothing to copy", "There is no result to copy.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(res)
        messagebox.showinfo("Copied", "Result copied to clipboard.")

if __name__ == "__main__":
    root = tk.Tk()
    app = UnitConverterApp(root)
    root.mainloop()
