import tkinter as tk
import random
import string

def generate_password():
    try:
        length = int(entry_length.get())
        if length < 4:
            result_label.config(text="Length must be at least 4 characters")
            return

        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))
        result_label.config(text=f"🔐 Generated Password:\n{password}")
    except ValueError:
        result_label.config(text="❌ Please enter a valid number")

# GUI setup
window = tk.Tk()
window.title("🔐 Password Generator")
window.geometry("400x250")
window.config(bg="#f0f0f0")

tk.Label(window, text="Password Generator", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

tk.Label(window, text="Enter Password Length:", font=("Arial", 12), bg="#f0f0f0").pack()
entry_length = tk.Entry(window, font=("Arial", 12))
entry_length.pack(pady=5)

tk.Button(window, text="Generate Password", font=("Arial", 12), command=generate_password).pack(pady=10)

result_label = tk.Label(window, text="", font=("Arial", 12), bg="#f0f0f0", fg="green", wraplength=350, justify="center")
result_label.pack(pady=10)

window.mainloop()
