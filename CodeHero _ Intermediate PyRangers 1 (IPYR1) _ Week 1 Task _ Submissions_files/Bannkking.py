import tkinter
from tkinter import messagebox, simpledialog

# === Data Storage ===
users = {}  # username: {"pin": 1234, "balance": 0, "loan": 0, "history": []}
exchange_rates = {"NGN": 1, "USD": 1500, "EUR": 1700, "GBP": 2000}  # NGN base

# === Main Window ===
window = tkinter.Tk()
window.title("Core Banking App")
window.geometry("400x600")
window.configure(bg="#222222")

current_user = None

# === Functions ===
def register_user():
    username = simpledialog.askstring("Register", "Enter Username:")
    pin = simpledialog.askstring("Register", "Enter 4-digit PIN:")

    if not username or not pin or not pin.isdigit() or len(pin) != 4:
        messagebox.showerror("Error", "Invalid registration details.")
        return

    if username in users:
        messagebox.showerror("Error", "Username already exists.")
        return

    users[username] = {"pin": pin, "balance": 0.0, "loan": 0.0, "history": []}
    messagebox.showinfo("Success", f"User '{username}' registered.")

def login_user():
    global current_user
    username = simpledialog.askstring("Login", "Enter Username:")
    pin = simpledialog.askstring("Login", "Enter PIN:")

    if username in users and users[username]["pin"] == pin:
        current_user = username
        messagebox.showinfo("Welcome", f"Logged in as {username}.")
    else:
        messagebox.showerror("Error", "Invalid login credentials.")

def check_login():
    if not current_user:
        messagebox.showerror("Access Denied", "Please login first.")
        return False
    return True

def show_balance():
    if check_login():
        bal = users[current_user]["balance"]
        messagebox.showinfo("Balance", f"₦{bal:.2f}")

def deposit():
    if check_login():
        try:
            amount = float(simpledialog.askstring("Deposit", "Enter amount:"))
            users[current_user]["balance"] += amount
            users[current_user]["history"].append(f"Deposited ₦{amount:.2f}")
            messagebox.showinfo("Success", f"₦{amount:.2f} deposited.")
        except:
            messagebox.showerror("Error", "Invalid amount.")

def withdraw():
    if check_login():
        try:
            amount = float(simpledialog.askstring("Withdraw", "Enter amount:"))
            if users[current_user]["balance"] >= amount:
                users[current_user]["balance"] -= amount
                users[current_user]["history"].append(f"Withdrew ₦{amount:.2f}")
                messagebox.showinfo("Success", f"₦{amount:.2f} withdrawn.")
            else:
                messagebox.showerror("Error", "Insufficient balance.")
        except:
            messagebox.showerror("Error", "Invalid amount.")

def apply_loan():
    if check_login():
        try:
            amount = float(simpledialog.askstring("Loan", "Enter loan amount:"))
            if amount <= users[current_user]["balance"] * 2:
                users[current_user]["balance"] += amount
                users[current_user]["loan"] += amount
                users[current_user]["history"].append(f"Loan of ₦{amount:.2f} approved.")
                messagebox.showinfo("Success", f"Loan approved. ₦{amount:.2f} added to balance.")
            else:
                messagebox.showerror("Denied", "Loan exceeds limit (max 2x balance).")
        except:
            messagebox.showerror("Error", "Invalid amount.")

def repay_loan():
    if check_login():
        try:
            amount = float(simpledialog.askstring("Repay Loan", "Enter amount to repay:"))
            loan = users[current_user]["loan"]
            balance = users[current_user]["balance"]
            if amount > loan:
                messagebox.showerror("Error", f"Loan balance is ₦{loan:.2f}. Cannot overpay.")
                return
            if amount > balance:
                messagebox.showerror("Error", f"Insufficient balance to repay ₦{amount:.2f}.")
                return
            users[current_user]["balance"] -= amount
            users[current_user]["loan"] -= amount
            users[current_user]["history"].append(f"Repaid ₦{amount:.2f} loan.")
            messagebox.showinfo("Success", f"Loan repayment of ₦{amount:.2f} successful.")
        except:
            messagebox.showerror("Error", "Invalid amount.")

def exchange_currency():
    if check_login():
        from_curr = simpledialog.askstring("Exchange", "From Currency (NGN/USD/EUR/GBP):").upper()
        to_curr = simpledialog.askstring("Exchange", "To Currency (NGN/USD/EUR/GBP):").upper()
        try:
            amount = float(simpledialog.askstring("Amount", f"Enter amount in {from_curr}:"))
        except:
            messagebox.showerror("Error", "Invalid amount.")
            return

        if from_curr not in exchange_rates or to_curr not in exchange_rates:
            messagebox.showerror("Error", "Unsupported currency.")
            return

        ngn_value = amount * exchange_rates[from_curr]
        converted = ngn_value / exchange_rates[to_curr]
        users[current_user]["history"].append(f"Converted {amount:.2f} {from_curr} to {converted:.2f} {to_curr}")
        messagebox.showinfo("Converted", f"{amount:.2f} {from_curr} = {converted:.2f} {to_curr}")

def show_history():
    if check_login():
        hist = users[current_user]["history"]
        if not hist:
            messagebox.showinfo("History", "No transactions yet.")
        else:
            messagebox.showinfo("History", "\n".join(hist))

# === Widgets ===
tkinter.Label(window, text="🏦 Core Banking System", bg="#222222", fg="#00FF99", font=("Arial", 18)).pack(pady=10)

tkinter.Button(window, text="🔐 Register", bg="#444444", fg="white", font=("Arial", 12), command=register_user).pack(pady=5)
tkinter.Button(window, text="🔑 Login", bg="#444444", fg="white", font=("Arial", 12), command=login_user).pack(pady=5)
tkinter.Button(window, text="💰 Check Balance", bg="#444444", fg="white", font=("Arial", 12), command=show_balance).pack(pady=5)
tkinter.Button(window, text="➕ Deposit", bg="#444444", fg="white", font=("Arial", 12), command=deposit).pack(pady=5)
tkinter.Button(window, text="➖ Withdraw", bg="#444444", fg="white", font=("Arial", 12), command=withdraw).pack(pady=5)
tkinter.Button(window, text="✅ Apply for Loan", bg="#444444", fg="white", font=("Arial", 12), command=apply_loan).pack(pady=5)
tkinter.Button(window, text="💳 Repay Loan", bg="#444444", fg="white", font=("Arial", 12), command=repay_loan).pack(pady=5)
tkinter.Button(window, text="💱 Currency Exchange", bg="#444444", fg="white", font=("Arial", 12), command=exchange_currency).pack(pady=5)
tkinter.Button(window, text="📜 Transaction History", bg="#444444", fg="white", font=("Arial", 12), command=show_history).pack(pady=5)

window.mainloop()
