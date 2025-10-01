import tkinter as tk

root = tk.Tk()
root.title("Password Entry")

tk.Label(root, text="Enter Password:").pack()

# Entry with hidden characters (*)
password_entry = tk.Entry(root, show="*")
password_entry.pack()

def get_password():
    password = password_entry.get()
    print(f"Password entered: {password}")

tk.Button(root, text="Submit", command=get_password).pack()

root.mainloop()
