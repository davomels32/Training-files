# Currency Exchange Program

# Fixed exchange rates to USD
exchange_rates_to_usd = {
    "USD": 1.0,
    "EUR": 1.1,
    "GBP": 1.3,
    "CAD": 0.75,
    "JPY": 0.007
}

# Display supported currencies
print("Welcome to Currency Exchange!")
print("Supported currencies: USD, EUR, GBP, CAD, JPY\n")

# Get user inputs
from_currency = input("Enter the currency you are converting from: ").upper()
to_currency = input("Enter the currency you are converting to: ").upper()
amount_str = input("Enter the amount to convert: ")

# Convert amount string to float
amount = float(amount_str)

# Check if currencies are valid
if from_currency not in exchange_rates_to_usd or to_currency not in exchange_rates_to_usd:
    print("Invalid currency selection.")
    exit()

# Convert to USD
amount_in_usd = amount * exchange_rates_to_usd[from_currency]

# Convert USD to target currency
converted_amount = amount_in_usd / exchange_rates_to_usd[to_currency]

# Display the result without rounding
print(f"\n{amount} {from_currency} is approximately {converted_amount} {to_currency}.")
