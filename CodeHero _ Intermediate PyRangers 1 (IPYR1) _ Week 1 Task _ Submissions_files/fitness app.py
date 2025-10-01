import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import os

# File to store logs
DATA_FILE = "fitness_logs.txt"

# Create the main application window
def main():
    app = FitnessTracker()
    app.mainloop()

class FitnessTracker(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Fitness Tracker")
        self.geometry("400x300")
        
        # Widgets for input
        self.create_widgets()

    def create_widgets(self):
        # Labels and entry fields
        tk.Label(self, text="Date (YYYY-MM-DD):").grid(row=0, column=0, pady=5)
        self.date_entry = tk.Entry(self, width=20)
        self.date_entry.grid(row=0, column=1, pady=5)

        tk.Label(self, text="Exercise Duration (mins):").grid(row=1, column=0, pady=5)
        self.exercise_entry = tk.Entry(self, width=20)
        self.exercise_entry.grid(row=1, column=1, pady=5)

        tk.Label(self, text="Calorie Intake:").grid(row=2, column=0, pady=5)
        self.calorie_entry = tk.Entry(self, width=20)
        self.calorie_entry.grid(row=2, column=1, pady=5)

        # Buttons
        tk.Button(self, text="Save Log", command=self.save_log).grid(row=3, column=0, pady=10)
        tk.Button(self, text="View Progress", command=self.show_graph).grid(row=3, column=1, pady=10)
        tk.Button(self, text="Clear Logs", command=self.clear_logs).grid(row=4, column=0, pady=10)
        tk.Button(self, text="Exit", command=self.quit).grid(row=4, column=1, pady=10)

    def save_log(self):
        # Get data from entries
        date = self.date_entry.get()
        exercise = self.exercise_entry.get()
        calorie = self.calorie_entry.get()

        if not date or not exercise or not calorie:
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            with open(DATA_FILE, "a") as file:
                file.write(f"{date},{exercise},{calorie}\n")
            messagebox.showinfo("Success", "Log saved successfully!")
            self.clear_entries()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save log: {e}")

    def show_graph(self):
        if not os.path.exists(DATA_FILE):
            messagebox.showerror("Error", "No logs found!")
            return
        
        dates, exercises, calories = [], [], []
        try:
            with open(DATA_FILE, "r") as file:
                for line in file:
                    date, exercise, calorie = line.strip().split(",")
                    dates.append(date)
                    exercises.append(int(exercise))
                    calories.append(int(calorie))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load logs: {e}")
            return
        
        # Plot data
        plt.figure(figsize=(10, 5))
        
        plt.subplot(1, 2, 1)
        plt.plot(dates, exercises, label="Exercise (mins)", marker="o")
        plt.xlabel("Date")
        plt.ylabel("Minutes")
        plt.title("Exercise Duration")
        plt.xticks(rotation=45)
        plt.legend()

        plt.subplot(1, 2, 2)
        plt.bar(dates, calories, color="orange", label="Calories")
        plt.xlabel("Date")
        plt.ylabel("Calories")
        plt.title("Calorie Intake")
        plt.xticks(rotation=45)
        plt.legend()

        plt.tight_layout()
        plt.show()

    def clear_logs(self):
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)
            messagebox.showinfo("Success", "Logs cleared successfully!")
        else:
            messagebox.showerror("Error", "No logs found to clear!")

    def clear_entries(self):
        self.date_entry.delete(0, tk.END)
        self.exercise_entry.delete(0, tk.END)
        self.calorie_entry.delete(0, tk.END)

if __name__ == "__main__":
    main()
