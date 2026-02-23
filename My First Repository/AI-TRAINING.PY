import tkinter as tk
from tkinter import ttk, messagebox

def calculate():
    try:
        L = float(entry_length.get())
        load = float(entry_load.get())
        beam_type = beam_var.get()
        load_type = load_var.get()

        if L <= 0 or load <= 0:
            raise ValueError

        # Simply Supported Beam
        if beam_type == "Simply Supported":
            if load_type == "Point Load (Center)":
                M = (load * L) / 4
                V = load / 2
            elif load_type == "UDL":
                M = (load * L**2) / 8
                V = (load * L) / 2

        # Cantilever Beam
        elif beam_type == "Cantilever":
            if load_type == "Point Load (End)":
                M = load * L
                V = load
            elif load_type == "UDL":
                M = (load * L**2) / 2
                V = load * L

        result_label.config(
            text=f"Maximum Shear Force = {V:.2f}\nMaximum Bending Moment = {M:.2f}"
        )

    except ValueError:
        messagebox.showerror("Error", "Enter valid positive numbers.")

# Main window
root = tk.Tk()
root.title("Beam Designer")
root.geometry("400x400")

title = tk.Label(root, text="Beam Designer Tool", font=("Arial", 14, "bold"))
title.pack(pady=10)

# Beam type selection
beam_var = tk.StringVar(value="Simply Supported")
tk.Label(root, text="Select Beam Type:").pack()
beam_menu = ttk.Combobox(root, textvariable=beam_var, state="readonly")
beam_menu["values"] = ("Simply Supported", "Cantilever")
beam_menu.pack()

# Load type selection
load_var = tk.StringVar(value="Point Load (Center)")
tk.Label(root, text="Select Load Type:").pack()
load_menu = ttk.Combobox(root, textvariable=load_var, state="readonly")
load_menu["values"] = (
    "Point Load (Center)",
    "Point Load (End)",
    "UDL"
)
load_menu.pack()

# Length input
tk.Label(root, text="Beam Length (L):").pack(pady=5)
entry_length = tk.Entry(root)
entry_length.pack()

# Load input
tk.Label(root, text="Load (P or w):").pack(pady=5)
entry_load = tk.Entry(root)
entry_load.pack()

# Calculate button
tk.Button(root, text="Calculate", command=calculate).pack(pady=15)

# Results
result_label = tk.Label(root, text="", font=("Arial", 11))
result_label.pack(pady=10)

root.mainloop()