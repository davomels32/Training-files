import tkinter
from tkinter import messagebox

# === Data Store ===
accounts = {}  # {username: {"password": str, "balance": float}}
current_user = None

# === Window Setup ===
window = tkinter.Tk()
window.title("Banking App")
window.geometry('340x440')
window.configure(bg='#333333')

# === Frames ===
login_frame = tkinter.Frame(window, bg='#333333')
register_frame = tkinter.Frame(window, bg='#333333')
bank_frame = tkinter.Frame(window, bg='#333333')

for frame in (login_frame, register_frame, bank_frame):
    frame.place(x=0, y=0, width=340, height=440)

def show_frame(frame):
    frame.tkraise()

# === Login Functions ===
def login():
    global current_user
    username = username_entry.get().strip()
    password = password_entry.get().strip()
    if username in accounts and accounts[username]["password"] == password:
        current_user = username
        messagebox.showinfo("Login Success", f"Welcome, {username}")
        show_frame(bank_frame)
    else:
        messagebox.showerror("Error", "Invalid login.")

# === Registration Function ===
def register():
    username = reg_username_entry.get().strip()
    password = reg_password_entry.get().strip()
    if username == "" or password == "":
        messagebox.showerror("Error", "Please fill in all fields.")
    elif username in accounts:
        messagebox.showerror("Error", "Account already exists.")
    else:
        accounts[username] = {"password": password, "balance": 0.0}
        messagebox.showinfo("Success", "Account created successfully.")
        show_frame(login_frame)

# === Banking Functions ===
def deposit():
    try:
        amount = float(amount_entry.get())
        accounts[current_user]["balance"] += amount
        messagebox.showinfo("Success", f"{amount} deposited.")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid amount.")

def withdraw():
    try:
        amount = float(amount_entry.get())
        if accounts[current_user]["balance"] >= amount:
            accounts[current_user]["balance"] -= amount
            messagebox.showinfo("Success", f"{amount} withdrawn.")
        else:
            messagebox.showerror("Error", "Insufficient funds.")
    except ValueError:
        messagebox.showerror("Error", "Enter a valid amount.")

def check_balance():
    balance = accounts[current_user]["balance"]
    messagebox.showinfo("Balance", f"Your balance is {balance}")

def logout():
    global current_user
    current_user = None
    amount_entry.delete(0, 'end')
    show_frame(login_frame)

# === Login Page Widgets ===
login_label = tkinter.Label(login_frame, text="Login", bg='#333333', fg="#FF3399", font=("Arial", 30))
username_label = tkinter.Label(login_frame, text="Username", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
username_entry = tkinter.Entry(login_frame, font=("Arial", 16))
password_label = tkinter.Label(login_frame, text="Password", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
password_entry = tkinter.Entry(login_frame, show="*", font=("Arial", 16))
login_button = tkinter.Button(login_frame, text="Login", bg="#FF3399", fg="#FFFFFF", font=("Arial", 16), command=login)
go_register_button = tkinter.Button(login_frame, text="Go to Register", bg="#444444", fg="#FFFFFF", font=("Arial", 12), command=lambda: show_frame(register_frame))

login_label.pack(pady=20)
username_label.pack()
username_entry.pack()
password_label.pack()
password_entry.pack()
login_button.pack(pady=10)
go_register_button.pack()

# === Register Page Widgets ===
register_label = tkinter.Label(register_frame, text="Register", bg='#333333', fg="#FF3399", font=("Arial", 30))
reg_user_label = tkinter.Label(register_frame, text="Username", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
reg_username_entry = tkinter.Entry(register_frame, font=("Arial", 16))
reg_pass_label = tkinter.Label(register_frame, text="Password", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
reg_password_entry = tkinter.Entry(register_frame, show="*", font=("Arial", 16))
register_button = tkinter.Button(register_frame, text="Register", bg="#FF3399", fg="#FFFFFF", font=("Arial", 16), command=register)
back_to_login_button = tkinter.Button(register_frame, text="Back to Login", bg="#444444", fg="#FFFFFF", font=("Arial", 12), command=lambda: show_frame(login_frame))

register_label.pack(pady=20)
reg_user_label.pack()
reg_username_entry.pack()
reg_pass_label.pack()
reg_password_entry.pack()
register_button.pack(pady=10)
back_to_login_button.pack()

# === Banking Page Widgets ===
bank_label = tkinter.Label(bank_frame, text="Bank Menu", bg='#333333', fg="#FF3399", font=("Arial", 26))
amount_label = tkinter.Label(bank_frame, text="Amount", bg='#333333', fg="#FFFFFF", font=("Arial", 16))
amount_entry = tkinter.Entry(bank_frame, font=("Arial", 16))
deposit_button = tkinter.Button(bank_frame, text="Deposit", bg="#FF3399", fg="#FFFFFF", font=("Arial", 16), command=deposit)
withdraw_button = tkinter.Button(bank_frame, text="Withdraw", bg="#FF3399", fg="#FFFFFF", font=("Arial", 16), command=withdraw)
balance_button = tkinter.Button(bank_frame, text="Check Balance", bg="#FF3399", fg="#FFFFFF", font=("Arial", 16), command=check_balance)
logout_button = tkinter.Button(bank_frame, text="Logout", bg="#444444", fg="#FFFFFF", font=("Arial", 14), command=logout)

bank_label.pack(pady=20)
amount_label.pack()
amount_entry.pack()
deposit_button.pack(pady=5)
withdraw_button.pack(pady=5)
balance_button.pack(pady=5)
logout_button.pack(pady=20)

# === Show Login Page First ===
show_frame(login_frame)
window.mainloop()
