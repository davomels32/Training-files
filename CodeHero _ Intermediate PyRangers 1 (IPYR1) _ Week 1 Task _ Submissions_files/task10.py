import tkinter as tk
from tkinter import messagebox, ttk


class FinanceManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Finance Manager")
        self.root.geometry("600x400")
        self.balance = 0
        self.transactions = []

        # Main frames
        self.main_frame = tk.Frame(root)
        self.main_frame.pack(pady=20)

        # Labels and Entries
        self.balance_label = tk.Label(self.main_frame, text=f"Current Balance: $0", font=("Arial", 14))
        self.balance_label.grid(row=0, column=0, columnspan=2, pady=10)

        self.amount_label = tk.Label(self.main_frame, text="Amount ($):")
        self.amount_label.grid(row=1, column=0, padx=10, sticky="e")
        self.amount_entry = tk.Entry(self.main_frame)
        self.amount_entry.grid(row=1, column=1, padx=10)

        self.desc_label = tk.Label(self.main_frame, text="Description:")
        self.desc_label.grid(row=2, column=0, padx=10, sticky="e")
        self.desc_entry = tk.Entry(self.main_frame)
        self.desc_entry.grid(row=2, column=1, padx=10)

        # Buttons
        self.add_income_button = tk.Button(self.main_frame, text="Add Income", command=self.add_income, bg="lightgreen")
        self.add_income_button.grid(row=3, column=0, pady=10)

        self.add_expense_button = tk.Button(self.main_frame, text="Add Expense", command=self.add_expense, bg="salmon")
        self.add_expense_button.grid(row=3, column=1, pady=10)

        self.history_button = tk.Button(root, text="View History", command=self.show_history)
        self.history_button.pack(pady=10)

    def add_income(self):
        self.process_transaction("Income")

    def add_expense(self):
        self.process_transaction("Expense")

    def process_transaction(self, transaction_type):
        try:
            amount = float(self.amount_entry.get())
            if amount <= 0:
                raise ValueError("Amount must be positive.")
            description = self.desc_entry.get()
            if not description:
                description = "No Description"

            if transaction_type == "Expense" and amount > self.balance:
                messagebox.showerror("Error", "Insufficient balance for this expense.")
                return

            if transaction_type == "Income":
                self.balance += amount
            else:
                self.balance -= amount

            self.transactions.append({"type": transaction_type, "amount": amount, "description": description})
            self.update_balance()
            self.clear_entries()
            messagebox.showinfo("Success", f"{transaction_type} added successfully!")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def update_balance(self):
        self.balance_label.config(text=f"Current Balance: ${self.balance:.2f}")

    def clear_entries(self):
        self.amount_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)

    def show_history(self):
        history_window = tk.Toplevel(self.root)
        history_window.title("Transaction History")
        history_window.geometry("400x300")

        tree = ttk.Treeview(history_window, columns=("Type", "Amount", "Description"), show="headings")
        tree.heading("Type", text="Type")
        tree.heading("Amount", text="Amount")
        tree.heading("Description", text="Description")
        tree.pack(fill=tk.BOTH, expand=True)

        for transaction in self.transactions:
            tree.insert("", tk.END, values=(transaction["type"], f"${transaction['amount']:.2f}", transaction["description"]))


if __name__ == "__main__":
    root = tk.Tk()
    app = FinanceManager(root)
    root.mainloop()
