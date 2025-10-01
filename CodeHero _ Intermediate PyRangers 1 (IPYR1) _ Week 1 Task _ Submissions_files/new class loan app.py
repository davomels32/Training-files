# Store loan records
loan_records = []


# Function to calculate EMI without math.pow
def calculate_emi(principal, annual_rate, months):
    monthly_rate = annual_rate / (12 * 100)
    if monthly_rate == 0:
        return round(principal / months, 2)

    # Basic power calculation without math.pow
    power = (1 + monthly_rate) ** months
    emi = (principal * monthly_rate * power) / (power - 1)
    return round(emi, 2)


# Function to apply for a loan
def apply_for_loan():
    try:
        amount = float(input("Enter loan amount (₦): "))
        rate = float(input("Enter annual interest rate (%): "))
        duration = int(input("Enter loan duration (months): "))

        emi = calculate_emi(amount, rate, duration)

        loan = {
            "amount": amount,
            "rate": rate,
            "duration": duration,
            "emi": emi
        }
        loan_records.append(loan)

        print(f"\nLoan Approved! Monthly EMI: ₦{emi}\n")
    except ValueError:
        print("Invalid input. Please enter numeric values.")


# Function to display loan history
def view_loan_history():
    if not loan_records:
        print("No loan history found.")
    else:
        print("\n--- Loan History ---")
        for idx, loan in enumerate(loan_records, start=1):
            print(f"{idx}. ₦{loan['amount']} at {loan['rate']}% for {loan['duration']} months | EMI: ₦{loan['emi']}")
        print()


# Main menu
def main():
    while True:
        print("\n=== Loan App Menu ===")
        print("1. Apply for a Loan")
        print("2. View Loan History")
        print("3. Exit")

        choice = input("Choose an option (1-3): ")

        if choice == '1':
            apply_for_loan()
        elif choice == '2':
            view_loan_history()
        elif choice == '3':
            print("Thank you for using the Loan App!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
