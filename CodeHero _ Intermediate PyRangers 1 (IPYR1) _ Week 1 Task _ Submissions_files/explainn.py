class LoanApp:
    def __init__(self):
        self.loan_records = []

    def cal (self, principal, annual_rate, months):
        monthly_rates = annual_rate / (12* 100)
        if monthly_rates ==0:
            return round(principal/ months, 2)
        power = (1+ monthly_rates)** months
        emi = (principal* monthly_rates * power) / (power - 1)
        return round(emi, 2)



d = LoanApp()
print("My EMI payment on 23000 is, $", d.cal(23000, 0.5, 12))