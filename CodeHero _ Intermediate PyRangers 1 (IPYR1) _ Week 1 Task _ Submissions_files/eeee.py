import tkinter as tk
from tkinter import messagebox

# In-memory "database"
users = {}  # {username: {"password": str, "balance": float}}
current_user = None

# ------------------------
# Main App Window
# ------------------------
window = tk.Tk()
window.title("Banking App")
window.geometry("400x500")
window.configure(bg='#333333')

# ------------------------
# Functions
# ------------------------
def register_user():
    username = reg_username_entry.get()
    password = reg_password_entry.get()

    if username in users:
        messagebox.showerror("Error", "Username already exists!")
    elif username == "" or password == "":
        messagebox.showerror("Error", "All fields are required!")
    else:
        users[username] = {"password": password, "balance": 0.0}
        messagebox.showinfo("Success", "Registration successful!")
        reg_username_entry.delete(0, tk.END)
        reg_password_entry.delete(0, tk.END)
        login_frame.tkraise()  # move back to login after registration

def login_user():
    global current_user
    username = login_username_entry.get()
    password = login_password_entry.get()

    if username in users and users[username]["password"] == password:
        current_user = username
        messagebox.showinfo("Login Success", f"Welcome {username}!")
        dashboard_frame.tkraise()
    else:
        messagebox.showerror("Error", "Invalid username or password")


# ------------------------
# Frames
# ------------------------
login_frame = tk.Frame(window, bg="#333333")
register_frame = tk.Frame(window, bg="#333333")
dashboard_frame = tk.Frame(window, bg="#333333")

for frame in (login_frame, register_frame, dashboard_frame):
    frame.place(x=0, y=0, width=400, height=500)

# ------------------------
# Login Frame
# ------------------------
login_label = tk.Label(login_frame, text="Login", bg='#333333', fg="#FF3399", font=("Arial", 30))
login_username_label = tk.Label(login_frame, text="Username", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
login_username_entry = tk.Entry(login_frame, font=("Arial", 16))
login_password_label = tk.Label(login_frame, text="Password", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
login_password_entry = tk.Entry(login_frame, show="*", font=("Arial", 16))
login_button = tk.Button(login_frame, text="Login", bg="#FF3399", fg="#FFFFFF", font=("Arial", 16), command=login_user)
to_register_button = tk.Button(login_frame, text="Register", bg="blue", fg="white", font=("Arial", 14), command=lambda: register_frame.tkraise())

login_label.pack(pady=20)
login_username_label.pack()
login_username_entry.pack()
login_password_label.pack()
login_password_entry.pack()
login_button.pack(pady=10)
to_register_button.pack()

# ------------------------
# Register Frame
# ------------------------
reg_label = tk.Label(register_frame, text="Register", bg='#333333', fg="#FF3399", font=("Arial", 30))
reg_username_label = tk.Label(register_frame, text="Username", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
reg_username_entry = tk.Entry(register_frame, font=("Arial", 16))
reg_password_label = tk.Label(register_frame, text="Password", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
reg_password_entry = tk.Entry(register_frame, show="*", font=("Arial", 16))
reg_button = tk.Button(register_frame, text="Create Account", bg="#FF3399", fg="#FFFFFF", font=("Arial", 16), command=register_user)
back_to_login_button = tk.Button(register_frame, text="Back to Login", bg="blue", fg="white", font=("Arial", 14), command=lambda: login_frame.tkraise())

reg_label.pack(pady=20)
reg_username_label.pack()
reg_username_entry.pack()
reg_password_label.pack()
reg_password_entry.pack()
reg_button.pack(pady=10)
back_to_login_button.pack()

# ------------------------
# Dashboard Frame
# ------------------------
dash_label = tk.Label(dashboard_frame, text="Bank Dashboard", bg='#333333', fg="#FF3399", font=("Arial", 26))
amount_label = tk.Label(dashboard_frame, text="Enter Amount", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
amount_entry = tk.Entry(dashboard_frame, font=("Arial", 16))

deposit_button = tk.Button(dashboard_frame, text="Deposit", bg="green", fg="white", font=("Arial", 16), command=deposit)
withdraw_button = tk.Button(dashboard_frame, text="Withdraw", bg="orange", fg="white", font=("Arial", 16), command=withdraw)
balance_button = tk.Button(dashboard_frame, text="Check Balance", bg="purple", fg="white", font=("Arial", 16), command=check_balance)
logout_button = tk.Button(dashboard_frame, text="Logout", bg="red", fg="white", font=("Arial", 16), command=lambda: login_frame.tkraise())

dash_label.pack(pady=20)
amount_label.pack()
amount_entry.pack()
deposit_button.pack(pady=5)
withdraw_button.pack(pady=5)
balance_button.pack(pady=5)
logout_button.pack(pady=10)

# ------------------------
# Start App
# ------------------------
login_frame.tkraise()
window.mainloop()
