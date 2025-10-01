import tkinter as tk
from tkinter import messagebox


class Company:
    def __init__(self, name, country, sales, market_value):
        self.name = name
        self.country = country
        self.sales = sales
        self.market_value = market_value

    def speak(self):
        return f"{self.name} is a company based in {self.country}. This year, so far they have made {self.sales} in sales and have a market value of {self.market_value}."


class JPMorganChase(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class BerkshireHathaway(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class SaudiAramco(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class ICBC(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class BankofAmerica(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class Amazon(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class ChinaConstructionBank(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class Microsoft(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class AgriculturalBankOfChina(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class Alphabet(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class ToyotaMotor(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class Apple(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class BankOfChina(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class ExxonMobil(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class HSBCHoldings(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class WellsFargo(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class Shell(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class PetroChina(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class UnitedHealthGroup(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


class Walmart(Company):
    def __init__(self, name, country, sales, market_value):
        super().__init__(name, country, sales, market_value)


# Initialize company instances
companies = {
    "JPMorgan Chase": JPMorganChase("JPMorgan Chase", "USA", "$252.91 B", "$588.09 B"),
    "Berkshire Hathaway": BerkshireHathaway("Berkshire Hathaway", "USA", "$368.96 B", "$899.14 B"),
    "Saudi Aramco": SaudiAramco("Saudi Aramco", "Saudi Arabia", "$489.07 B", "$1.91 T"),
    "ICBC": ICBC("ICBC", "China", "$223.85 B", "$215.2 B"),
    "Bank of America": BankofAmerica("Bank of America", "USA", "$183.28 B", "$307.26 B"),
    "Amazon": Amazon("Amazon", "USA", "$590.74 B", "$1.92 T"),
    "China Construction Bank": ChinaConstructionBank("China Construction Bank", "China", "$199.84 B", "$187.5 B"),
    "Microsoft": Microsoft("Microsoft", "USA", "$236.58 B", "$3.12 T"),
    "Agricultural Bank of China": AgriculturalBankOfChina("Agricultural Bank of China", "China", "$193.5 B",
                                                          "$170.94 B"),
    "Alphabet": Alphabet("Alphabet", "USA", "$317.92 B", "$2.1 T"),
    "Toyota Motor": ToyotaMotor("Toyota Motor", "Japan", "$311.86 B", "$274.89 B"),
    "Apple": Apple("Apple", "USA", "$381.62 B", "$2.9 T"),
    "Bank of China": BankOfChina("Bank of China", "China", "$173.29 B", "$145.68 B"),
    "ExxonMobil": ExxonMobil("ExxonMobil", "USA", "$331.92 B", "$536.7 B"),
    "HSBC Holdings": HSBCHoldings("HSBC Holdings", "UK", "$144.9 B", "$166.45 B"),
    "Wells Fargo": WellsFargo("Wells Fargo", "USA", "$120.14 B", "$212.94 B"),
    "Shell": Shell("Shell", "UK", "$289.74 B", "$228.51 B"),
    "PetroChina": PetroChina("PetroChina", "China", "$399.1 B", "$177.61 B"),
    "UnitedHealth Group": UnitedHealthGroup("UnitedHealth Group", "USA", "$379.49 B", "$482.86 B"),
    "Walmart": Walmart("Walmart", "USA", "$657.33 B", "$521.07 B")
}

root = tk.Tk()
root.title("Top 20 Publicly Traded Companies")

main_menu = tk.Frame(root)
main_menu.pack(fill="both", expand=True)


def show_company_info(company_name):
    company = companies[company_name]
    messagebox.showinfo(company_name, company.speak())


def show_main_menu():
    for widget in main_menu.winfo_children():
        widget.destroy()

    tk.Label(main_menu, text="Welcome to the analysis of the top 20 largest publicly traded companies.").pack(pady=10)
    tk.Label(main_menu, text="Click on a company name to see more information.").pack(pady=10)

    for company_name in companies.keys():
        tk.Button(main_menu, text=company_name, command=lambda name=company_name: show_company_info(name)).pack(pady=5)

    tk.Button(main_menu, text="Quit", command=root.quit).pack(pady=10)


show_main_menu()

root.mainloop()



