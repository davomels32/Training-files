import tkinter
from tkinter import ttk, messagebox, filedialog
import csv
import datetime
from matplotlib import pyplot as plt

# === Data Storage ===
expenses = []
categories = ["Food", "Transport", "Utilities", "Entertainment", "Other"]

# === Main Window ===
window = tkinter.Tk()
window.title("Expense Tracker")
window.geometry('700x600')
window.configure(bg='#333333')

# === Container Frame ===
container = tkinter.Frame(window, bg='#333333')
container.pack(fill="both", expand=True)

# === Pages ===
entry_frame = tkinter.Frame(container, bg='#333333')
history_frame = tkinter.Frame(container, bg='#333333')

for frame in (entry_frame, history_frame):
    frame.place(x=0, y=0, width=700, height=600)

# === Functions ===
def add_expense():
    try:
        amt = float(amount_entry.get())
        cat = category_combo.get()
        date = date_entry.get()
        note = note_entry.get()
        if not date:
            date = datetime.date.today().isoformat()
        expenses.append({"Amount": amt, "Category": cat, "Date": date, "Note": note})
        messagebox.showinfo("Success", "Expense added!")
        clear_entries()
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid amount.")

def clear_entries():
    amount_entry.delete(0, tkinter.END)
    note_entry.delete(0, tkinter.END)

def add_category():
    new_cat = new_category_entry.get().strip()
    if new_cat and new_cat not in categories:
        categories.append(new_cat)
        category_combo['values'] = categories
        messagebox.showinfo("Success", "Category added.")
        new_category_entry.delete(0, tkinter.END)
    else:
        messagebox.showerror("Error", "Invalid or duplicate category.")

def show_history():
    if not expenses:
        messagebox.showinfo("Expense History", "No expenses recorded.")
        return
    entries = []
    for exp in expenses:
        entries.append(
            f"{exp['Date']} - {exp['Category']} - ${exp['Amount']:.2f} - {exp['Note']}"
        )
    messagebox.showinfo("Expense History", "\n".join(entries))

def show_summary():
    summary = {}
    for exp in expenses:
        month = exp["Date"][:7]
        if month not in summary:
            summary[month] = 0.0
        summary[month] += exp["Amount"]

    if not summary:
        messagebox.showinfo("Monthly Summary", "No data.")
        return

    result = "\n".join([f"{month}: ${total:.2f}" for month, total in summary.items()])
    messagebox.showinfo("Monthly Summary", result)

def filter_expenses():
    keyword = search_entry.get().strip().lower()
    results = []
    for exp in expenses:
        if (
            keyword in exp["Category"].lower()
            or keyword in exp["Note"].lower()
            or keyword in exp["Date"]
        ):
            results.append(
                f"{exp['Date']} - {exp['Category']} - ${exp['Amount']:.2f} - {exp['Note']}"
            )
    if results:
        messagebox.showinfo("Filtered Expenses", "\n".join(results))
    else:
        messagebox.showinfo("Filtered Expenses", "No matching expenses found.")

def export_csv():
    if not expenses:
        messagebox.showerror("Error", "No expenses to export.")
        return
    file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")])
    if file_path:
        with open(file_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Amount", "Note"])
            for exp in expenses:
                writer.writerow([exp["Date"], exp["Category"], exp["Amount"], exp["Note"]])
        messagebox.showinfo("Exported", "Expenses saved successfully!")

def show_chart():
    if not expenses:
        messagebox.showerror("Error", "No data to display.")
        return

    summary = {}
    for exp in expenses:
        cat = exp["Category"]
        if cat not in summary:
            summary[cat] = 0.0
        summary[cat] += exp["Amount"]

    labels = list(summary.keys())
    sizes = list(summary.values())

    plt.figure(figsize=(6,6))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title("Expenses by Category")
    plt.show()

# === Entry Frame Widgets ===
entry_title = tkinter.Label(entry_frame, text="Add Expense", bg='#333333', fg="#FF3399", font=("Arial", 24))

amount_label = tkinter.Label(entry_frame, text="Amount", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
amount_entry = tkinter.Entry(entry_frame, font=("Arial", 14))

category_label = tkinter.Label(entry_frame, text="Category", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
category_combo = ttk.Combobox(entry_frame, values=categories, font=("Arial", 14))
category_combo.set(categories[0])

date_label = tkinter.Label(entry_frame, text="Date (YYYY-MM-DD)", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
date_entry = tkinter.Entry(entry_frame, font=("Arial", 14))

note_label = tkinter.Label(entry_frame, text="Note", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
note_entry = tkinter.Entry(entry_frame, font=("Arial", 14))

add_button = tkinter.Button(entry_frame, text="Add Expense", bg="#FF3399", fg="#FFFFFF", font=("Arial", 14), command=add_expense)
to_history_button = tkinter.Button(entry_frame, text="View Expenses", bg="#333333", fg="#FF3399", font=("Arial", 12), bd=0, command=history_frame.tkraise)

# Category Management
new_category_entry = tkinter.Entry(entry_frame, font=("Arial", 14))
add_category_button = tkinter.Button(entry_frame, text="Add Category", bg="#666666", fg="#FFFFFF", font=("Arial", 12), command=add_category)

# Pack Entry Frame
entry_title.pack(pady=10)
amount_label.pack()
amount_entry.pack()
category_label.pack()
category_combo.pack()
date_label.pack()
date_entry.pack()
note_label.pack()
note_entry.pack()
add_button.pack(pady=10)
new_category_entry.pack()
add_category_button.pack(pady=5)
to_history_button.pack(pady=10)

# === History Frame Widgets ===
history_title = tkinter.Label(history_frame, text="Expense History", bg='#333333', fg="#FF3399", font=("Arial", 24))

search_entry = tkinter.Entry(history_frame, font=("Arial", 14))
search_button = tkinter.Button(history_frame, text="Search/Filter", bg="#666666", fg="#FFFFFF", font=("Arial", 12), command=filter_expenses)
show_history_button = tkinter.Button(history_frame, text="Show All Expenses", bg="#666666", fg="#FFFFFF", font=("Arial", 12), command=show_history)
summary_button = tkinter.Button(history_frame, text="Monthly Summary", bg="#666666", fg="#FFFFFF", font=("Arial", 12), command=show_summary)
chart_button = tkinter.Button(history_frame, text="Show Chart", bg="#666666", fg="#FFFFFF", font=("Arial", 12), command=show_chart)
export_button = tkinter.Button(history_frame, text="Export CSV", bg="#666666", fg="#FFFFFF", font=("Arial", 12), command=export_csv)
back_button = tkinter.Button(history_frame, text="Add Expenses", bg="#333333", fg="#FF3399", font=("Arial", 12), bd=0, command=entry_frame.tkraise)

# Pack History Frame
history_title.pack(pady=10)
search_entry.pack(pady=5)
search_button.pack(pady=5)
show_history_button.pack(pady=5)
summary_button.pack(pady=5)
chart_button.pack(pady=5)
export_button.pack(pady=5)
back_button.pack(pady=10)

# Start with Entry Frame
entry_frame.tkraise()
window.mainloop()
