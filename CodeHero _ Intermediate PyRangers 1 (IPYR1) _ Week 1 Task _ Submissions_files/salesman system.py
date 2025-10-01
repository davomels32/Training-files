import pandas as pd
import matplotlib.pyplot as plt

def load_data(filename):
    try:
        data = pd.read_csv(filename)
        print("Sales data loaded successfully.")
        return data
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
    return None

def calculate_revenue(data):
    if data is not None:
        data['Revenue'] = data['Units Sold'] * data['Price per Unit']
        print("Revenue calculated.")
    else:
        print("Data not loaded. Please load data first.")

def display_summary(data):
    if data is not None:
        print("\nSales Summary:")
        print(data[['Product', 'Units Sold', 'Price per Unit', 'Revenue']])
    else:
        print("Data not loaded. Please load data first.")

def plot_revenue_bar(data):
    if data is not None:
        plt.figure(figsize=(10, 6))
        plt.bar(data['Product'], data['Revenue'], color='teal')
        plt.title('Revenue per Product')
        plt.xlabel('Product')
        plt.ylabel('Revenue')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    else:
        print("Data not loaded. Please load data first.")

def plot_sales_pie(data):
    if data is not None:
        plt.figure(figsize=(8, 8))
        plt.pie(data['Units Sold'], labels=data['Product'], autopct='%1.1f%%', startangle=140)
        plt.title('Sales Contribution by Product')
        plt.show()
    else:
        print("Data not loaded. Please load data first.")

def main():
    sales_file = 'expenses.csv'
    data = load_data(sales_file)
    if data is not None:
        calculate_revenue(data)
        display_summary(data)
        plot_revenue_bar(data)
        plot_sales_pie(data)

if __name__ == "__main__":
    main()
