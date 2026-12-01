import tkinter as tk

#Color palette
YELLOW = "#FFDB00"
BLUE = "#0058A3"
WHITE = "#FFFFFF"

# Typography
TITLE_FONT = ("Impact", 18)
BODY_FONT = ("Open Sans", 10)
BODY_BOLD = ("Open Sans", 10, "bold")
BUTTON_FONT = ("Open Sans", 11, "bold")

# Unit definitions by category
UNIT_CATEGORIES = {
    "Length": {
        "Meters": 1.0,
        "Kilometers": 1000.0,
        "Centimeters": 0.01,
        "Millimeters": 0.001,
        "Inches": 0.0254,
        "Feet": 0.3048,
        "Yards": 0.9144,
        "Miles": 1609.344,
    },
    "Weight": {
        "Kilograms": 1.0,
        "Grams": 0.001,
        "Milligrams": 0.000001,
        "Pounds": 0.45359237,
        "Ounces": 0.02834952,
    },
    "Temperature": ["Celsius", "Fahrenheit", "Kelvin"],
    "Volume": {
        "Liters": 1.0,
        "Milliliters": 0.001,
        "Gallons (US)": 3.78541,
        "Cups (US)": 0.236588,
    },
}

def convert_temperature(value, from_u, to_u):
    if from_u == to_u:
        return value
    # Convert input to Celsius
    if from_u == "Fahrenheit":
        celsius = (value - 32.0) * 5.0 / 9.0
    elif from_u == "Kelvin":
        celsius = value - 273.15
    else:
        celsius = value

    # Convert Celsius to target unit
    if to_u == "Fahrenheit":
        return (celsius * 9.0 / 5.0) + 32.0
    elif to_u == "Kelvin":
        return celsius + 273.15
    return celsius


def convert(*args):
    raw_value = input_var.get().strip()
    if not raw_value:
        output_var.set("")
        return
    try:
        value = float(raw_value)
        category = category_var.get()
        from_unit = from_unit_var.get()
        to_unit = to_unit_var.get()

        if category == "Temperature":
            result = convert_temperature(value, from_unit, to_unit)
        else:
            factors = UNIT_CATEGORIES[category]
            base_value = value * factors[from_unit]
            result = base_value / factors[to_unit]

        output_var.set(f"{result:.6g}")
    except ValueError:
        output_var.set("Invalid")


def on_category_change(*args):
    category = category_var.get()
    units_data = UNIT_CATEGORIES[category]
    units = (
        list(units_data.keys()) if isinstance(units_data, dict) else units_data
    )

    # Refresh source dropdown options
    from_menu = from_dropdown["menu"]
    from_menu.delete(0, "end")
    for unit in units:
        from_menu.add_command(
            label=unit, command=tk._setit(from_unit_var, unit)
        )

    # Refresh target dropdown options
    to_menu = to_dropdown["menu"]
    to_menu.delete(0, "end")
    for unit in units:
        to_menu.add_command(label=unit, command=tk._setit(to_unit_var, unit))

    from_unit_var.set(units[0])
    to_unit_var.set(units[1] if len(units) > 1 else units[0])
    convert()


def style_dropdown(dropdown, width):
    dropdown.config(
        width=width,
        font=BODY_BOLD,
        bg=BLUE,
        fg=YELLOW,
        activebackground=BLUE,
        activeforeground=WHITE,
        highlightthickness=1,
        highlightbackground=WHITE,
        relief="flat",
    )
    dropdown["menu"].config(
        font=BODY_FONT,
        bg=WHITE,
        fg=BLUE,
        activebackground=BLUE,
        activeforeground=YELLOW,
    )


# Main window setup
root = tk.Tk()
root.title("Unit Converter")
root.geometry("340x250")
root.resizable(False, False)
root.configure(bg=YELLOW)

# Title 
title_label = tk.Label(
    root,
    text="UNIT CONVERTER",
    font=TITLE_FONT,
    bg=YELLOW,
    fg=BLUE,
)
title_label.pack(pady=(12, 8))

# State variables
category_var = tk.StringVar(value="Length")
input_var = tk.StringVar(value="1")
output_var = tk.StringVar()
from_unit_var = tk.StringVar(value="Meters")
to_unit_var = tk.StringVar(value="Feet")

# Category selector 
category_frame = tk.Frame(root, bg=YELLOW)
category_frame.pack(pady=(0, 8))

category_label = tk.Label(
    category_frame,
    text="Category:",
    font=BODY_BOLD,
    bg=YELLOW,
    fg=BLUE,
)
category_label.pack(side="left", padx=(0, 6))

category_dropdown = tk.OptionMenu(
    category_frame, category_var, *UNIT_CATEGORIES.keys()
)
style_dropdown(category_dropdown, width=13)
category_dropdown.pack(side="left")

# Conversion grid frame
frame = tk.Frame(root, bg=YELLOW)
frame.pack(pady=2)

initial_units = list(UNIT_CATEGORIES["Length"].keys())

# Row 1: Input entry and source unit dropdown
input_entry = tk.Entry(
    frame,
    textvariable=input_var,
    width=10,
    font=BODY_BOLD,
    bg=WHITE,
    fg=BLUE,
    insertbackground=BLUE,
    relief="solid",
    bd=1,
    justify="center",
)
input_entry.grid(row=0, column=0, padx=8, pady=5)

from_dropdown = tk.OptionMenu(frame, from_unit_var, *initial_units)
style_dropdown(from_dropdown, width=12)
from_dropdown.grid(row=0, column=1, padx=8, pady=5)

# Row 2: Output entry and target unit dropdown
output_entry = tk.Entry(
    frame,
    textvariable=output_var,
    width=10,
    font=BODY_BOLD,
    bg=WHITE,
    fg=BLUE,
    readonlybackground=WHITE,
    relief="solid",
    bd=1,
    justify="center",
    state="readonly",
)
output_entry.grid(row=1, column=0, padx=8, pady=5)

to_dropdown = tk.OptionMenu(frame, to_unit_var, *initial_units)
style_dropdown(to_dropdown, width=12)
to_dropdown.grid(row=1, column=1, padx=8, pady=5)

# Convert button
button_frame = tk.Frame(root, bg=WHITE, padx=2, pady=2)
button_frame.pack(pady=(12, 10))

convert_btn = tk.Button(
    button_frame,
    text="CONVERT",
    command=convert,
    font=BUTTON_FONT,
    bg=BLUE,
    fg=WHITE,
    activebackground=BLUE,
    activeforeground=YELLOW,
    relief="raised",
    bd=3,
    padx=26,
    pady=4,
    cursor="hand2",
)
convert_btn.pack()

category_var.trace_add("write", on_category_change)
input_var.trace_add("write", convert)
from_unit_var.trace_add("write", convert)
to_unit_var.trace_add("write", convert)

convert()

root.mainloop()