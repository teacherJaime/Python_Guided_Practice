import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Login")
app.geometry("360x300")
app.resizable(False, False)

title = ctk.CTkLabel(app, text="Login", 
font=("Poppins", 24, "bold"))
title.pack(pady=(40, 20))

username_entry = ctk.CTkEntry(
    app,
    width=250,
    height=40,
    placeholder_text="Username"
)
username_entry.pack(pady=8)

password_entry = ctk.CTkEntry(
    app,
    width=250,
    height=40,
    placeholder_text="Password",
    show="*"
)
password_entry.pack(pady=8)

login_button = ctk.CTkButton(
    app,
    width=250,
    height=40,
    text="Login",
)
login_button.pack(pady=20)

app.mainloop()