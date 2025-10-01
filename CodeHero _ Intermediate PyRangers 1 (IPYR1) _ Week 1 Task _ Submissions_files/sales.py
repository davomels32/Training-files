# Global Variables
total_sales = 0
days = 0


# Function to add daily sales to total sales
def add_daily_sales(sales):
    global total_sales
    total_sales += sales


# Function to calculate average daily sales
def calculate_average_sales():
    global total_sales, days
    if days == 0:
        return 0
    return total_sales / days


# Main function
def main():
    global days
    print("===== Sales Analysis Program =====")
    d = input("Enter the employee's name")
    print(f'{d}, Record')
    days = int(input("Enter the number of days: "))

    # Input daily sales for each day
    print("\nEnter the daily sales for each day:")
    for i in range(1, days + 1):
        sales = float(input(f"Day {i}: "))
        add_daily_sales(sales)

    # Calculate total sales and average daily sales
    total = total_sales
    average = calculate_average_sales()

    # Display results
    print("\nTotal Sales: $", total)
    print("Average Daily Sales: $", average)


# Call main function

if __name__ == "__main__":
    main()
