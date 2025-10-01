import pandas as pd
import matplotlib.pyplot as plt

# Define the StudentData class
class StudentData:
    def __init__(self, filename):
        self.filename = filename
        self.data = None

    def load_data(self):
        try:
            self.data = pd.read_csv(self.filename)
            print("Data loaded successfully.")
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")
        except Exception as e:
            print(f"An error occurred: {e}")

    def calculate_averages(self):
        if self.data is not None:
            self.data['Average'] = self.data[['Math', 'Science', 'English']].mean(axis=1)
            print("Averages calculated.")
        else:
            print("Data not loaded. Please load data first.")

    def display_summary(self):
        if self.data is not None:
            print("\nStudent Summary:")
            print(self.data[['Name', 'Average']])
        else:
            print("Data not loaded. Please load data first.")

    def plot_averages(self):
        if self.data is not None:
            plt.figure(figsize=(10,6))
            plt.bar(self.data['Name'], self.data['Average'], color='skyblue')
            plt.title('Student Average Scores')
            plt.xlabel('Student')
            plt.ylabel('Average Score')
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()
        else:
            print("Data not loaded. Please load data first.")

# Example usage
def main():
    # Replace 'students.csv' with your CSV file name
    student_file = 'students.csv'
    student_data = StudentData(student_file)

    student_data.load_data()
    student_data.calculate_averages()
    student_data.display_summary()
    student_data.plot_averages()

if __name__ == "__main__":
    main()
