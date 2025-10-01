import tkinter as tk
from tkinter import messagebox, ttk
import csv
import os

root = tk.Tk()
root.title("Personal Finance Manager")
root.geometry("600x500")

data = {"income": [], "expenses": [], "savings": []}

def add_transaction():
    category = category_var.get()
    amount = float(amount_entry.get())
    if category == "Income":
        data["income"].append(amount)
    elif category == "Expense":
        data["expenses"].append(amount)
    elif category == "Savings Goal":
        data["savings"].append(amount)
    update_summary()

def update_summary():
    income_total = sum(data["income"])
    expense_total = sum(data["expenses"])
    savings_total = sum(data["savings"])
    summary_label.config(text=f"Income: ${income_total} | Expenses: ${expense_total} | Savings Goal: ${savings_total}")

def check_budget_alert():
    if sum(data["expenses"]) > budget_limit:
        messagebox.showwarning("Budget Alert", "Expenses exceeded the budget limit!")

def export_to_csv():
    with open("finance_data.csv", "w", newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Category", "Amount"])
        for category, amounts in data.items():
            for amount in amounts:
                writer.writerow([category, amount])
    messagebox.showinfo("Export", "Data exported to finance_data.csv")

category_var = tk.StringVar(value="Income")
categories = ["Income", "Expense", "Savings Goal"]
category_menu = ttk.Combobox(root, textvariable=category_var, values=categories)
category_menu.pack()

amount_label = tk.Label(root, text="Amount:")
amount_label.pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

add_button = tk.Button(root, text="Add Transaction", command=add_transaction)
add_button.pack()

summary_label = tk.Label(root, text="Income: $0 | Expenses: $0 | Savings Goal: $0")
summary_label.pack()

budget_limit = 500
budget_alert_button = tk.Button(root, text="Check Budget", command=check_budget_alert)
budget_alert_button.pack()

export_button = tk.Button(root, text="Export to CSV", command=export_to_csv)
export_button.pack()

root.mainloop()
