import tkinter
from tkinter import messagebox
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# === Data Storage ===
expenses = []

# === Add Expense Function ===
def add_expense():
    try:
        amount = float(amount_entry.get())
        category = category_var.get()
        note = note_entry.get()
        date = datetime.now().strftime("%Y-%m-%d")
        expenses.append({'amount': amount, 'category': category, 'note': note, 'date': date})
        messagebox.showinfo("Success", "Expense added!")
        update_expense_list()
        amount_entry.delete(0, tkinter.END)
        note_entry.delete(0, tkinter.END)
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter a valid amount.")

# === Update Listbox ===
def update_expense_list():
    expense_list.delete(0, tkinter.END)
    for exp in expenses:
        entry = f"{exp['date']} | ₦{exp['amount']} | {exp['category']} | {exp['note']}"
        expense_list.insert(tkinter.END, entry)

# === Show Chart ===
def show_chart():
    category_totals = {}
    for exp in expenses:
        category_totals[exp['category']] = category_totals.get(exp['category'], 0) + exp['amount']
    
    if not category_totals:
        messagebox.showinfo("No data", "No expenses to show.")
        return

    fig, ax = plt.subplots()
    ax.pie(category_totals.values(), labels=category_totals.keys(), autopct='%1.1f%%')
    ax.set_title("Expense by Category")

    chart_window = tkinter.Toplevel(window)
    chart_window.title("Spending Chart")
    canvas = FigureCanvasTkAgg(fig, master=chart_window)
    canvas.draw()
    canvas.get_tk_widget().pack()

# === UI Setup ===
window = tkinter.Tk()
window.title("Expense Tracker")
window.geometry('360x600')
window.configure(bg='#333333')

# === Labels and Inputs ===
title_label = tkinter.Label(window, text="Expense Tracker", bg='#333333', fg="#FF3399", font=("Arial", 24))
title_label.pack(pady=10)

amount_label = tkinter.Label(window, text="Amount", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
amount_label.pack()
amount_entry = tkinter.Entry(window, font=("Arial", 14))
amount_entry.pack()

category_label = tkinter.Label(window, text="Category", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
category_label.pack()
category_var = tkinter.StringVar(value="Food")
categories = ("Food", "Transport", "Utilities", "Entertainment", "Other")
category_spinbox = tkinter.Spinbox(window, values=categories, textvariable=category_var, font=("Arial", 14))
category_spinbox.pack()

note_label = tkinter.Label(window, text="Note", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
note_label.pack()
note_entry = tkinter.Entry(window, font=("Arial", 14))
note_entry.pack()

add_button = tkinter.Button(window, text="Add Expense", bg="#FF3399", fg="#FFFFFF", font=("Arial", 14), command=add_expense)
add_button.pack(pady=5)

chart_button = tkinter.Button(window, text="Show Chart", bg="#2196F3", fg="#FFFFFF", font=("Arial", 14), command=show_chart)
chart_button.pack(pady=5)

# === Expense List ===
list_label = tkinter.Label(window, text="Expense History", bg='#333333', fg="#FFCC00", font=("Arial", 14))
list_label.pack(pady=(15, 5))
expense_list = tkinter.Listbox(window, font=("Arial", 12), width=40)
expense_list.pack(pady=5, fill="both", expand=True)

# === Start the GUI ===
window.mainloop()
