

import tkinter as tk
import warnings
from tkinter import ttk, messagebox, simpledialog
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from datetime import datetime
import os
user_accounts = {}
def register():
    username = entry_signup_username.get()
    password = entry_signup_password.get()

    if username in user_accounts:
        messagebox.showerror("Registration Failed", "Username already exists.")
    elif username == "" or password == "":
        messagebox.showerror("Registration Failed", "Please fill in all fields.")
    else:
        user_accounts[username] = password
        messagebox.showinfo("Registration Success", "Account created successfully!")
        entry_signup_username.delete(0, tk.END)
        entry_signup_password.delete(0, tk.END)

def validate_login():
    username = entry_login_username.get()
    password = entry_login_password.get()

    if username in user_accounts and user_accounts[username] == password:
        messagebox.showinfo("Login Success", "Welcome!")
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

root = tk.Tk()
root.title("Login Page")

frame_login = tk.Frame(root)
frame_login.pack(pady=20)

label_login_username = tk.Label(frame_login, text="Username:")
label_login_username.pack(pady=5)

entry_login_username = tk.Entry(frame_login)
entry_login_username.pack(pady=5)

label_login_password = tk.Label(frame_login, text="Password:")
label_login_password.pack(pady=5)

entry_login_password = tk.Entry(frame_login, show="*")
entry_login_password.pack(pady=5)

button_login = tk.Button(frame_login, text="Login", command=validate_login)
button_login.pack(pady=10)

frame_signup = tk.Frame(root)
frame_signup.pack(pady=20)

label_signup_username = tk.Label(frame_signup, text="Create Username:")
label_signup_username.pack(pady=5)

entry_signup_username = tk.Entry(frame_signup)
entry_signup_username.pack(pady=5)

label_signup_password = tk.Label(frame_signup, text="Create Password:")
label_signup_password.pack(pady=5)

entry_signup_password = tk.Entry(frame_signup, show="*")
entry_signup_password.pack(pady=5)

button_signup = tk.Button(frame_signup, text="Sign Up", command=register)
button_signup.pack(pady=10)

root.mainloop()


# Suppress FutureWarning
warnings.simplefilter(action='ignore', category=FutureWarning)


class ExpenseManager:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Expense Manager")

        self.expense_data = pd.DataFrame(columns=['Date', 'Category', 'Amount'])

        self.create_gui()

    def create_gui(self):
        tab_control = ttk.Notebook(self.root)

        tab1 = ttk.Frame(tab_control)
        tab_control.add(tab1, text='Expenses')
        tab1.pack(fill='both')

        self.tree = ttk.Treeview(tab1, columns=list(self.expense_data.columns), show='headings')
        for col in self.expense_data.columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)

        self.tree.pack(pady=10)

        delete_button = tk.Button(self.root, text="Delete Expense", command=self.delete_expense)
        delete_button.pack(pady=5)

        tab2 = ttk.Frame(tab_control)
        tab_control.add(tab2, text='Expense Chart')
        tab2.pack(fill='both')

        self.fig, (self.ax1, self.ax2) = plt.subplots(1, 2, figsize=(12, 5))

        canvas = FigureCanvasTkAgg(self.fig, master=tab2)
        canvas.draw()
        canvas.get_tk_widget().pack()

        tab_control.pack(expand=1, fill='both')

        add_button = tk.Button(self.root, text="Add Expense", command=self.add_expense)
        add_button.pack(pady=5)

        save_button = tk.Button(self.root, text="Save Expenses", command=self.save_expenses)
        save_button.pack(pady=5)

        load_button = tk.Button(self.root, text="Load Expenses", command=self.load_expenses)
        load_button.pack(pady=5)

    def add_expense(self):
        try:
            category = simpledialog.askstring("Enter Category", "Enter expense category:")
            amount = simpledialog.askfloat("Enter Amount", "Enter expense amount:")
            if category and amount:
                date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                new_row = pd.DataFrame({'Date': [date], 'Category': [category], 'Amount': [amount]})
                self.expense_data = pd.concat([self.expense_data, new_row], ignore_index=True)
                self.update_gui()
            else:
                messagebox.showerror("Error", "Category and Amount must be provided.")
        except ValueError:
            messagebox.showerror("Error", "Invalid Amount. Please enter a valid number.")

    def delete_expense(self):
        selected_item = self.tree.selection()
        if selected_item:
            item_values = self.tree.item(selected_item)['values']
            self.expense_data = self.expense_data[self.expense_data.apply(tuple, axis=1) != item_values]
            self.update_gui()
        else:
            messagebox.showerror("Error", "Please select an expense to delete.")

    def update_gui(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for i, row in self.expense_data.iterrows():
            self.tree.insert("", "end", values=list(row))

        self.ax1.clear()
        self.ax1.pie(self.expense_data.groupby('Category')['Amount'].sum(), labels=self.expense_data['Category'].unique(), autopct='%1.1f%%')
        self.ax1.set_title('Expense Distribution')

        self.ax2.clear()
        self.ax2.bar(self.expense_data['Date'], self.expense_data['Amount'], color='skyblue')
        self.ax2.set_xlabel('Date')
        self.ax2.set_ylabel('Amount')
        self.ax2.set_title('Expense Timeline')

        self.fig.tight_layout()
        self.fig.canvas.draw()

    def save_expenses(self):
        file_path = os.path.join(os.getcwd(), 'expenses.csv')
        self.expense_data.to_csv(file_path, index=False)
        messagebox.showinfo("Expenses Saved", "Expense data saved successfully!")

    def load_expenses(self):
        file_path = os.path.join(os.getcwd(), 'expenses.csv')
        if os.path.exists(file_path):
            self.expense_data = pd.read_csv(file_path)
            self.update_gui()
            messagebox.showinfo("Expenses Loaded", "Expense data loaded successfully!")
        else:
            messagebox.showerror("Error", "No expense data found. Please save expenses first.")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    expense_manager = ExpenseManager()
    expense_manager.run()
