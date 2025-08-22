import tkinter as tk
from tkinter import messagebox

def submit_form():
    name = entry_name.get().strip()
    email = entry_email.get().strip()
    message = text_message.get("1.0", tk.END).strip()

    # Validation
    if not name or not email or not message:
        messagebox.showerror("Error", "All fields are required!")
        return
    if "@" not in email or "." not in email:
        messagebox.showerror("Error", "Invalid email address!")
        return

    # Display result in label
    result_label.config(
        text=f"Submitted:\nName: {name}\nEmail: {email}\nMessage: {message}"
    )

def clear_form():
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    text_message.delete("1.0", tk.END)
    result_label.config(text="")  # Clear result

# Main window
root = tk.Tk()
root.title("Contact Us Form")
root.geometry("400x450")
root.resizable(False, False)

# Name
tk.Label(root, text="Name:", font=("Arial", 12)).pack(anchor="w", padx=20, pady=(20, 5))
entry_name = tk.Entry(root, width=40, font=("Arial", 12))
entry_name.pack(padx=20)

# Email
tk.Label(root, text="Email:", font=("Arial", 12)).pack(anchor="w", padx=20, pady=(15, 5))
entry_email = tk.Entry(root, width=40, font=("Arial", 12))
entry_email.pack(padx=20)

# Message
tk.Label(root, text="Message:", font=("Arial", 12)).pack(anchor="w", padx=20, pady=(15, 5))
text_message = tk.Text(root, width=40, height=5, font=("Arial", 12))
text_message.pack(padx=20)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=15)

submit_btn = tk.Button(btn_frame, text="Submit", command=submit_form, bg="#4CAF50", fg="white", font=("Arial", 12), width=10)
submit_btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(btn_frame, text="Clear", command=clear_form, bg="#f44336", fg="white", font=("Arial", 12), width=10)
clear_btn.grid(row=0, column=1, padx=10)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 11), justify="left", fg="blue")
result_label.pack(pady=20)

root.mainloop()
