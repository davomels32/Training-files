class LoanApp:
    def __init__(self):
        self.loan_records = []

    def calculate_emi(self, principal, annual_rate, months):
        monthly_rate = annual_rate / (12 * 100)
        if monthly_rate == 0:
            return round(principal / months, 2)

        power = (1 + monthly_rate) ** months
        emi = (principal * monthly_rate * power) / (power - 1)
        return round(emi, 2)

    def apply_for_loan(self):
        try:
            amount = float(input("Enter loan amount (₦): "))
            rate = float(input("Enter annual interest rate (%): "))
            duration = int(input("Enter loan duration (months): "))

            emi = self.calculate_emi(amount, rate, duration)

            loan = {
                "amount": amount,
                "rate": rate,
                "duration": duration,
                "emi": emi
            }
            self.loan_records.append(loan)

            print(f"\nLoan Approved! Monthly EMI: ₦{emi}\n")
        except ValueError:
            print("Invalid input. Please enter numeric values.")

    def view_loan_history(self):
        if not self.loan_records:
            print("No loan history found.")
        else:
            print("\n--- Loan History ---")
            for idx, loan in enumerate(self.loan_records, start=1):
                print(f"{idx}. ₦{loan['amount']} at {loan['rate']}% for {loan['duration']} months | EMI: ₦{loan['emi']}")
            print()

    def run(self):
        while True:
            print("\n=== Loan App Menu ===")
            print("1. Apply for a Loan")
            print("2. View Loan History")
            print("3. Exit")

            choice = input("Choose an option (1-3): ")

            if choice == '1':
                self.apply_for_loan()
            elif choice == '2':
                self.view_loan_history()
            elif choice == '3':
                print("Thank you for using the Loan App!")
                break
            else:
                print("Invalid choice. Please try again.")

a = LoanApp
#if __name__ == "__main__":
#    app = LoanApp()
#    app.run()
