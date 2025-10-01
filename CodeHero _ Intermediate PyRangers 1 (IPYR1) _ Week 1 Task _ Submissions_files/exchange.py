# Fixed exchange rates relative to USD
exchange_rates = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.78,
    "CAD": 1.34,
    "JPY": 141.5
}
user = input("Enter the your name: ")
print(f"{user} Welcome to the Currency Exchange Program!")
print("Available currencies: USD, EUR, GBP, CAD, JPY")

# Ask user input
from_currency = input("Enter the currency you have: ").upper()
to_currency = input("Enter the currency you want to convert to: ").upper()
amount = float(input("Enter the amount to convert: "))

# Check if currencies exist
if from_currency in exchange_rates and to_currency in exchange_rates:
    # Convert to USD first
    amount_in_usd = amount / exchange_rates[from_currency]
    # Convert USD to target currency
    converted_amount = amount_in_usd * exchange_rates[to_currency]
    # Round result
    converted_amount = round(converted_amount, 2)
    print(f"{amount} {from_currency} = {converted_amount} {to_currency}")
else:
    print("Error: One or both currencies are invalid.")
