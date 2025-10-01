import pandas as pd
import matplotlib.pyplot as plt

class DataAnalysisTool:
    def __init__(self):
        self.data = None

    def load_data(self, file_path, file_type='csv'):
        if file_type.lower() == 'csv':
            self.data = pd.read_csv(file_path)
        elif file_type.lower() == 'excel':
            self.data = pd.read_excel(file_path)
        else:
            print("Unsupported file type. Please provide a CSV or Excel file.")

    def display_data_head(self, num_rows=5):
        if self.data is not None:
            print(self.data.head(num_rows))
        else:
            print("No data loaded.")

    def describe_data(self):
        if self.data is not None:
            print(self.data.describe())
        else:
            print("No data loaded.")

    def visualize_data(self, x_column, y_column):
        if self.data is not None:
            plt.figure(figsize=(10, 6))
            plt.scatter(self.data[x_column], self.data[y_column])
            plt.xlabel(x_column)
            plt.ylabel(y_column)
            plt.title(f"{x_column} vs {y_column}")
            plt.grid(True)
            plt.show()
        else:
            print("No data loaded.")

def main():
    data_tool = DataAnalysisTool()

    file_path = input("Enter file path: ")
    file_type = input("Enter file type (csv or excel): ")

    data_tool.load_data(file_path, file_type)

    while True:
        print("\nData Analysis Tool Menu:")
        print("1. Display Data Head")
        print("2. Describe Data")
        print("3. Visualize Data")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            num_rows = int(input("Enter number of rows to display: "))
            data_tool.display_data_head(num_rows)
        elif choice == "2":
            data_tool.describe_data()
        elif choice == "3":
            x_column = input("Enter X column name: ")
            y_column = input("Enter Y column name: ")
            data_tool.visualize_data(x_column, y_column)
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
