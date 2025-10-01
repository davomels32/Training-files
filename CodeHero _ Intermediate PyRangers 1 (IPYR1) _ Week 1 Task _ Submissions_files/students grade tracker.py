import tkinter as tk
from tkinter import messagebox

class GradeTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Grade Tracker")
        
        # Create entry widgets for student information
        self.name_label = tk.Label(root, text="Name:")
        self.name_label.grid(row=0, column=0)
        self.name_entry = tk.Entry(root)
        self.name_entry.grid(row=0, column=1)
        
        self.class_label = tk.Label(root, text="Class:")
        self.class_label.grid(row=1, column=0)
        self.class_entry = tk.Entry(root)
        self.class_entry.grid(row=1, column=1)
        
        self.age_label = tk.Label(root, text="Age:")
        self.age_label.grid(row=2, column=0)
        self.age_entry = tk.Entry(root)
        self.age_entry.grid(row=2, column=1)
        
        self.courses = ["Course1", "Course2", "Course3", "Course4", "Course5", "Course6", "Course7", "Course8"]
        self.course_entries = {}
        for i, course in enumerate(self.courses):
            label = tk.Label(root, text=f"{course}:")
            label.grid(row=3+i, column=0)
            entry = tk.Entry(root)
            entry.grid(row=3+i, column=1)
            self.course_entries[course] = entry
        
        # Add buttons
        self.calculate_button = tk.Button(root, text="Calculate Average", command=self.calculate_average)
        self.calculate_button.grid(row=11, column=0)
        
        self.report_button = tk.Button(root, text="Generate Report", command=self.generate_report)
        self.report_button.grid(row=11, column=1)

    def calculate_average(self):
        try:
            total = 0
            count = 0
            for course in self.courses:
                grade = float(self.course_entries[course].get())
                total += grade
                count += 1
            average = total / count
            self.average = average
            messagebox.showinfo("Average", f"Average Grade: {average:.2f}")
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numeric grades.")

    def generate_report(self):
        try:
            name = self.name_entry.get()
            class_name = self.class_entry.get()
            age = self.age_entry.get()
            report = f"Student Name: {name}\nClass: {class_name}\nAge: {age}\n"
            report += "\nGrades:\n"
            for course in self.courses:
                grade = float(self.course_entries[course].get())
                report += f"{course}: {grade} ({self.get_letter_grade(grade)})\n"
            report += f"\nAverage Grade: {self.average:.2f} ({self.get_letter_grade(self.average)})"
            messagebox.showinfo("Report", report)
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numeric grades.")

    def get_letter_grade(self, grade):
        if grade >= 90:
            return 'A'
        elif grade >= 80:
            return 'B'
        elif grade >= 70:
            return 'C'
        elif grade >= 60:
            return 'D'
        else:
            return 'F'

if __name__ == "__main__":
    root = tk.Tk()
    app = GradeTracker(root)
    root.mainloop()
