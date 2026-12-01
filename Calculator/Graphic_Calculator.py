import tkinter as tk
from tkinter import messagebox

def calculate(operation):
    try:
        # Obtain and convert the input values
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")
        return

    # Perform the selected operation
    if operation == "add":
        result = num1 + num2
        symbol = "+"
    elif operation == "subtract":
        result = num1 - num2
        symbol = "-"
    elif operation == "multiply":
        result = num1 * num2
        symbol = "*"
    elif operation == "divide":
        if num2 == 0:
            messagebox.showerror("Math Error", "Division by zero is undefined.")
            return
        result = num1 / num2
        symbol = "/"
    elif operation == "power":
        result = num1 ** num2
        symbol = "^"

    # Display the result in the display label
    # Format integers cleanly while leaving floats intact
    formatted_res = int(result) if result.is_integer() else round(result, 6)
    label_result.config(text=f"{num1} {symbol} {num2} = {formatted_res}")

def clear_fields():
    entry_num1.delete(0, tk.END)
    entry_num2.delete(0, tk.END)
    label_result.config(text="0")

# Graphic settings
BG_COLOR = "#D6D6D6"        # Light gray main window background
FRAME_BG = "#E8E8E8"        # Slightly lighter gray for containers
TEXT_COLOR = "#D32F2F"      # Red text color
ENTRY_BG = "#FFFFFF"        # White entry boxes background
DIGITAL_FONT = ("Courier", 12, "bold")
TITLE_FONT = ("Courier", 14, "bold")

# Set up the main window
root = tk.Tk()
root.title("CALCULATOR")
root.geometry("380x420")
root.resizable(False, False)
root.configure(bg=BG_COLOR)

# Main Title
label_title = tk.Label(
    root, 
    text="CALCULATOR", 
    font=TITLE_FONT, 
    fg=TEXT_COLOR, 
    bg=BG_COLOR
)
label_title.pack(pady=12)

# Frame for text inputs
frame_inputs = tk.Frame(root, bg=FRAME_BG, bd=1, relief="solid")
frame_inputs.pack(pady=8, padx=20, fill="x")

tk.Label(
    frame_inputs, 
    text="First Number:", 
    font=DIGITAL_FONT, 
    fg=TEXT_COLOR, 
    bg=FRAME_BG
).grid(row=0, column=0, padx=8, pady=8, sticky="e")

entry_num1 = tk.Entry(
    frame_inputs, 
    width=14, 
    font=DIGITAL_FONT, 
    fg=TEXT_COLOR, 
    bg=ENTRY_BG, 
    insertbackground=TEXT_COLOR,
    relief="sunken"
)
entry_num1.grid(row=0, column=1, padx=8, pady=8)

tk.Label(
    frame_inputs, 
    text="Second Number:", 
    font=DIGITAL_FONT, 
    fg=TEXT_COLOR, 
    bg=FRAME_BG
).grid(row=1, column=0, padx=8, pady=8, sticky="e")

entry_num2 = tk.Entry(
    frame_inputs, 
    width=14, 
    font=DIGITAL_FONT, 
    fg=TEXT_COLOR, 
    bg=ENTRY_BG, 
    insertbackground=TEXT_COLOR,
    relief="sunken"
)
entry_num2.grid(row=1, column=1, padx=8, pady=8)

# Frame for operation buttons
frame_buttons = tk.Frame(root, bg=BG_COLOR)
frame_buttons.pack(pady=10)

btn_kwargs = {
    "font": DIGITAL_FONT,
    "fg": TEXT_COLOR,
    "bg": "#FFFFFF",
    "activeforeground": "#FFFFFF",
    "activebackground": TEXT_COLOR,
    "relief": "raised",
    "bd": 2
}

btn_add = tk.Button(frame_buttons, text="+ Add", width=12, command=lambda: calculate("add"), **btn_kwargs)
btn_add.grid(row=0, column=0, padx=5, pady=5)

btn_sub = tk.Button(frame_buttons, text="- Subtract", width=12, command=lambda: calculate("subtract"), **btn_kwargs)
btn_sub.grid(row=0, column=1, padx=5, pady=5)

btn_mul = tk.Button(frame_buttons, text="* Multiply", width=12, command=lambda: calculate("multiply"), **btn_kwargs)
btn_mul.grid(row=1, column=0, padx=5, pady=5)

btn_div = tk.Button(frame_buttons, text="/ Divide", width=12, command=lambda: calculate("divide"), **btn_kwargs)
btn_div.grid(row=1, column=1, padx=5, pady=5)

btn_pow = tk.Button(frame_buttons, text="^ Power", width=26, command=lambda: calculate("power"), **btn_kwargs)
btn_pow.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

# Digital Screen display for result
frame_display = tk.Frame(root, bg="#1E1E1E", bd=3, relief="sunken")
frame_display.pack(pady=10, padx=20, fill="x")

label_result = tk.Label(
    frame_display, 
    text="0", 
    font=("Courier", 14, "bold"), 
    fg=TEXT_COLOR, 
    bg="#FFFFFF", 
    anchor="e",
    padx=10,
    pady=6
)
label_result.pack(fill="x")

# Clear Button
btn_clear = tk.Button(root, text="Clear", width=12, command=clear_fields, **btn_kwargs)
btn_clear.pack(pady=5)

# Start the application loop
root.mainloop()