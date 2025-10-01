import tkinter as tk
from tkinter import ttk, messagebox

# === Data Store ===
accounts = {}  # Stores account info: {username: {'password': ..., 'balance': ...}}
current_user = None  # Track logged-in user

# === Main Window ===
window = tk.Tk()
window.title("Banking App")
window.geometry("400x400")
window.configure(bg="#f0f0f0")

# === Container for Pages ===
container = tk.Frame(window)
container.pack(fill="both", expand=True)

# === Define Frames ===
login_frame = tk.Frame(container, bg="#f0f0f0")
register_frame = tk.Frame(container, bg="#f0f0f0")
bank_frame = tk.Frame(container, bg="#f0f0f0")

for frame in (login_frame, register_frame, bank_frame):
    frame.place(x=0, y=0, width=400, height=400)

# === Page Functions ===
def show_login():
    login_frame.tkraise()

def show_register():
    register_frame.tkraise()

def show_bank_page():
    bank_frame.tkraise()

# === Registration Logic ===
def register_account():
    username = reg_username_entry.get().strip()
    password = reg_password_entry.get().strip()

    if username == "" or password == "":
        messagebox.showerror("Error", "Please fill all fields.")
    elif username in accounts:
        messagebox.showerror("Error", "Account already exists.")
    else:
        accounts[username] = {'password': password, 'balance': 0.0}
        messagebox.showinfo("Success", "Registration successful!")
        show_login()

# === Login Logic ===
def login_account():
    global current_user
    username = login_username_entry.get().strip()
    password = login_password_entry.get().strip()

    if username in accounts and accounts[username]['password'] == password:
        current_user = username
        messagebox.showinfo("Login Success", f"Welcome, {username}!")
        show_bank_page()
    else:
        messagebox.showerror("Error", "Invalid credentials.")

# === Banking Logic ===
def deposit_money():
    try:
        amount = float(amount_entry.get())
        accounts[current_user]['balance'] += amount
        messagebox.showinfo("Success", f"Deposited {amount}.")
    except ValueError:
        messagebox.showerror("Error", "Invalid amount.")

def withdraw_money():
    try:
        amount = float(amount_entry.get())
        if accounts[current_user]['balance'] >= amount:
            accounts[current_user]['balance'] -= amount
            messagebox.showinfo("Success", f"Withdrew {amount}.")
        else:
            messagebox.showerror("Error", "Insufficient funds.")
    except ValueError:
        messagebox.showerror("Error", "Invalid amount.")

def check_balance():
    balance = accounts[current_user]['balance']
    messagebox.showinfo("Balance", f"Balance: {balance}")

def logout():
    global current_user
    current_user = None
    show_login()

# === LOGIN FRAME ===
tk.Label(login_frame, text="Login", font=("Arial", 20), bg="#f0f0f0").pack(pady=20)

tk.Label(login_frame, text="Username:", bg="#f0f0f0").pack()
login_username_entry = ttk.Entry(login_frame)
login_username_entry.pack(pady=5)

tk.Label(login_frame, text="Password:", bg="#f0f0f0").pack()
login_password_entry = ttk.Entry(login_frame, show="*")
login_password_entry.pack(pady=5)

ttk.Button(login_frame, text="Login", command=login_account).pack(pady=10)
ttk.Button(login_frame, text="Go to Register", command=show_register).pack()

# === REGISTER FRAME ===
tk.Label(register_frame, text="Register", font=("Arial", 20), bg="#f0f0f0").pack(pady=20)

tk.Label(register_frame, text="Username:", bg="#f0f0f0").pack()
reg_username_entry = ttk.Entry(register_frame)
reg_username_entry.pack(pady=5)

tk.Label(register_frame, text="Password:", bg="#f0f0f0").pack()
reg_password_entry = ttk.Entry(register_frame, show="*")
reg_password_entry.pack(pady=5)

ttk.Button(register_frame, text="Register", command=register_account).pack(pady=10)
ttk.Button(register_frame, text="Go to Login", command=show_login).pack()

# === BANK FRAME ===
tk.Label(bank_frame, text="Banking System", font=("Arial", 20), bg="#f0f0f0").pack(pady=20)

tk.Label(bank_frame, text="Amount:", bg="#f0f0f0").pack()
amount_entry = ttk.Entry(bank_frame)
amount_entry.pack(pady=5)

btn_frame = ttk.Frame(bank_frame)
btn_frame.pack(pady=15)

ttk.Button(btn_frame, text="Deposit", command=deposit_money).grid(row=0, column=0, padx=5)
ttk.Button(btn_frame, text="Withdraw", command=withdraw_money).grid(row=0, column=1, padx=5)
ttk.Button(btn_frame, text="Check Balance", command=check_balance).grid(row=1, column=0, columnspan=2, pady=5)
ttk.Button(bank_frame, text="Logout", command=logout).pack(pady=10)

# === Start with Login Page ===
show_login()
window.mainloop()
