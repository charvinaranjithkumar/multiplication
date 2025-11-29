import tkinter as tk
from tkinter import messagebox

# ----------------- Create Main Window -----------------
root = tk.Tk()
root.title("✨ Cute Multiplier ✨")
root.geometry("400x300")
root.configure(bg="#FDE2E2")  # soft pastel pink background
root.resizable(False, False)

# ----------------- Fonts & Colors -----------------
label_font = ("Comic Sans MS", 14, "bold")
entry_font = ("Arial", 12)
button_font = ("Arial", 12, "bold")

# ----------------- Functions -----------------
def multiply_numbers():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        product = num1 * num2
        result_label.config(text=f"💖 Result: {product} 💖")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers!")

# ----------------- Widgets -----------------
title_label = tk.Label(root, text="🎀 Cute Multiplier 🎀", bg="#FDE2E2",
                       fg="#FF6F91", font=("Comic Sans MS", 18, "bold"))
title_label.pack(pady=10)

entry_frame = tk.Frame(root, bg="#FDE2E2")
entry_frame.pack(pady=20)

# First number
entry1_label = tk.Label(entry_frame, text="Number 1:", bg="#FDE2E2", fg="#FF6F91", font=label_font)
entry1_label.grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry1 = tk.Entry(entry_frame, font=entry_font, bg="#FFF0F5", fg="#FF4D6D", width=12, justify="center")
entry1.grid(row=0, column=1, pady=5)

# Second number
entry2_label = tk.Label(entry_frame, text="Number 2:", bg="#FDE2E2", fg="#FF6F91", font=label_font)
entry2_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry2 = tk.Entry(entry_frame, font=entry_font, bg="#FFF0F5", fg="#FF4D6D", width=12, justify="center")
entry2.grid(row=1, column=1, pady=5)

# Multiply button
multiply_button = tk.Button(root, text="💖 Multiply 💖", font=button_font, bg="#FFB6C1", fg="#8B0000",
                            activebackground="#FF69B4", activeforeground="#FFFFFF", command=multiply_numbers,
                            relief="raised", bd=5)
multiply_button.pack(pady=15)

# Result label
result_label = tk.Label(root, text="", bg="#FDE2E2", fg="#FF1493", font=("Comic Sans MS", 16, "bold"))
result_label.pack(pady=10)

# ----------------- Run the application -----------------
root.mainloop()
