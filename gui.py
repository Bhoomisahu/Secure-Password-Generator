import re
import tkinter as tk
import string
import secrets
from tkinter import messagebox


#1. Application window
root = tk.Tk()

root.title("Secure Password Generator")
root.geometry("450x700")
root.configure(bg="#1e293b")
root.resizable(False, False)

#2. Heading
heading = tk.Label(
    root,
    text="Secure Pasword Generator",
    font=("Arial", 18, "bold"),
    bg="#1e293b",
    fg="white"
)


heading.pack(pady=25)


#3. Password length label
length_label = tk.Label(
    root,
    text="Password Length",
    font=("Arial", 12),
    bg="#1e293b",
    fg="white"
)

length_label.pack()

#4.Password length slider
length_slider = tk.Scale(
    root,
    from_=8,
    to=64,
    orient="horizontal",
    length=300,
    bg="#1e293b",
    fg="white",
    highlightthickness=0  
)


length_slider.set(12)
length_slider.pack(pady=10)

#5. Checkbox variables
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

#6. Character Selection options
options = [
    ("Include Uppercase Letters", upper_var),
    ("Include Lowercase Letters", lower_var),
    ("Include Numbers", digits_var),
    ("Include Special Characters", symbols_var)
]

for text, variable in options:
    tk.Checkbutton(
        root,
        text=text,
        variable=variable,
        bg="#1e293b",
        fg="white",
        selectcolor="#334155",
        activeforeground="white",
        font=("Arial",11)
).pack(anchor="w",padx=65, pady=5)

def check_strength(password):
    score = 0

    if len(password) >= 12:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"[0-9]", password):
        score += 1

    if re.search(r"[^a-zA-Z0-9]",password):
        score += 1

    if score <= 2:
        return "Weak"  
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


dark_mode = True

def toggle_theme():
    global dark_mode

    dark_mode = not dark_mode

    print("Dark mode:", dark_mode)

    if dark_mode:
        bg_color = "#1e293b"
        fg_color = "white"
        theme_button.config(text="Light Mode")
    else:
        bg_color = "#f1f5f9"
        fg_color = "1e293b"
        theme_button.config(text="Dark Mode")

    root.config(bg=bg_color)

    for widget in root.winfo_children():
        if isinstance(widget, tk.Checkbutton):
            widget.config(
                bg=bg_color,
                fg=fg_color,
                activebackground=bg_color,
                activeforeground=fg_color,
                selectcolor=bg_color
            )

        elif isinstance(widget, (tk.Label,tk.Scale)):
            widget.config(bg=bg_color, fg=fg_color)


    strength = check_strength(password_var.get())


    if password_var.get():
        colors = {
            "Weak": "#ef4444",
            "Medium": "#ca8a04",
            "Strong": "#16a34a"

        }
        strength_label.config(fg=colors[strength])

def copy_password():
    password = password_var.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "Please generate a password first."
        )
        return 

    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()


    messagebox.showinfo(
        "Success",
        "Password copied successfully!"
    )

def generate_password():
    length = length_slider.get()
    selected_groups = []

    if upper_var.get():
        selected_groups.append(string.ascii_uppercase)

    if lower_var.get():
        selected_groups.append(string.ascii_lowercase)

    if digits_var.get():
        selected_groups.append(string.digits)

    if symbols_var.get():
        selected_groups.append(string.punctuation)

    if not selected_groups:
        messagebox.showwarning(
            "Warning",
            "Select at Least one character type."
        )
            
        return

    characters = ''.join(selected_groups)
    password = []

    for group in selected_groups:
        password.append(secrets.choice(group))

    for i in range(length - len(password)):
        password.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password)

    password = ''.join(password)

    password_var.set(password)

    strength = check_strength(password)

    if strength == "Weak":
        color = "#ef4444"
    elif strength == "Medium":
        color = "#eab308"
    else:
        color = "#22c55e"

    strength_label.config(
        text="Password Strength:" + strength,
         fg=color
    )


 #7. Generate password button
generate_button = tk.Button(
     root,
     text="Generate Password",
     font=("Arial", 12,"bold"),
     bg="#0283c7",
     fg="white",
     width=25,
     command=generate_password
 )   

generate_button.pack(pady=20)

password_var = tk.StringVar()

password_entry = tk.Entry(
    root,
    textvariable=password_var,
    font=("Arial", 14),
    width=30,
    justify="center",
    state="readonly"
)
password_entry.pack(pady=10)

strength_label = tk.Label(
    root,
    text="Password Strength: --",
    font=("Arial", 12, "bold"),
    bg="#1e293b",
    fg="white"
)

strength_label.pack(pady=10)

copy_button = tk.Button(
    root,
    text="Copy Password",
    font=("Arial", 12, "bold"),
    bg="#16a34a",
    fg="white",
    width=25,
    command=copy_password
    
)
copy_button.pack(pady=10)
 

theme_button = tk.Button(
    root,
    text="Light Mode",
    font=("Arial", 11, "bold"),
    bg="#64748b",
    fg="white",
    width=20,
    command=toggle_theme

)
theme_button.pack(pady=10)

#8. Run application
root.mainloop()