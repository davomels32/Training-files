import pandas as pd
import matplotlib.pyplot as plt

class SalesData:
    def __init__(self, filename):
        self.filename = filename
        self.data = None

    def load_data(self):
        try:
            self.data = pd.read_csv(self.filename)
            print("Sales data loaded successfully.")
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")
        except Exception as e:
            print(f"An error occurred: {e}")

    def calculate_revenue(self):
        if self.data is not None:
            self.data['Revenue'] = self.data['Units Sold'] * self.data['Price per Unit']
            print("Revenue calculated.")
        else:
            print("Data not loaded. Please load data first.")

    def display_summary(self):
        if self.data is not None:
            print("\nSales Summary:")
            print(self.data[['Product', 'Units Sold', 'Price per Unit', 'Revenue']])
        else:
            print("Data not loaded. Please load data first.")

    def plot_revenue_bar(self):
        if self.data is not None:
            plt.figure(figsize=(10,6))
            plt.bar(self.data['Product'], self.data['Revenue'], color='teal')
            plt.title('Revenue per Product')
            plt.xlabel('Product')
            plt.ylabel('Revenue')
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()
        else:
            print("Data not loaded. Please load data first.")

    def plot_sales_pie(self):
        if self.data is not None:
            plt.figure(figsize=(8,8))
            plt.pie(self.data['Units Sold'], labels=self.data['Product'], autopct='%1.1f%%', startangle=140)
            plt.title('Sales Contribution by Product')
            plt.show()
        else:
            print("Data not loaded. Please load data first.")

def main():
    sales_file = 'sales.csv'
    sales_data = SalesData(sales_file)

    sales_data.load_data()
    sales_data.calculate_revenue()
    sales_data.display_summary()
    sales_data.plot_revenue_bar()
    sales_data.plot_sales_pie()

if __name__ == "__main__":
    main()
