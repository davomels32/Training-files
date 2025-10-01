import tkinter
from tkinter import messagebox
from tkinter import *


# Display the Exchange Rate Value

exchange_rates = {
"USD": 1.0,
    "EUR": 0.93,
    "GBP": 0.78,
    "JPY": 144.25,
    "CAD": 1.35,
    "NGN": 1500,
    "INR": 83,
}

window = tkinter.Tk()
window.title("Exchange Rates ")
window.geometry("300x500")

def convert_currency():
    try:
        amount = float(amount_entry.get())
        from_currency = from_currency_var.get().strip()
        to_currency = to_currency_var.get().strip()

        if not from_currency or not to_currency:
            messagebox.showerror("Error", "Please select both currencies.")
            return
        if from_currency == to_currency:
            messagebox.showerror("Error", "Please select two different currencies.")
            return

        # Convert from base currency to USD
        amount_in_usd = amount / exchange_rates[from_currency]
        # Convert from USD to target currency
        converted = amount_in_usd * exchange_rates[to_currency]

        result_label.config(
            text=f"{amount:.2f} {from_currency} = {converted:.2f} {to_currency}"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")
    except KeyError:
        messagebox.showerror("Error", "Invalid currency selection.")




title_label = tkinter.Label(window, text="Exchange Rate Converter", font=("Arial", 16))
title_label.pack(pady=10)

amount_label = tkinter.Label(window, text=  "Amount", font= ("Arial", 14) )
amount_label.pack(pady=12)

amount_entry = tkinter.Entry(window, font= ("Arial", 14))
amount_entry.pack(pady=12)


from_label = tkinter.Label(window, text="Currency you have", font= ("Arial", 14))
from_label.pack(pady= 10)

from_currency_var = tkinter.StringVar()
spin =tkinter.Spinbox(window, values=tuple(exchange_rates.keys()),font= ("Arial", 14), textvariable= from_currency_var)

spin.pack(pady=10)

to_label = tkinter.Label(
    window,
    text="Currency You Want:",
    font=("Arial", 14)
)
to_label.pack(pady=5)

to_currency_var = tkinter.StringVar()
to_spinbox = tkinter.Spinbox(
    window,
    values=tuple(exchange_rates.keys()),
    font=("Arial", 12),
    textvariable=to_currency_var,
    wrap=True
)
to_spinbox.pack(pady=5)

convert_button = tkinter.Button(
    window,
    text="Convert",

    font=("Arial", 14),
    command=convert_currency
)
convert_button.pack(pady=20)

result_label = tkinter.Label(
    window,
    text="",

    font=("Arial", 16)
)
result_label.pack(pady=20)









window.mainloop()

