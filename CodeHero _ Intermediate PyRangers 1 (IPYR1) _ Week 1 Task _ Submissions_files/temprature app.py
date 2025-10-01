while True:
    print("\n🌡️ Temperature Conversion")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Back to Main Menu")

    choice = input("Choose an option (1-3): ")

    if choice == '1':
        celsius_input = input("Enter temperature in Celsius: ")
        if celsius_input.replace('.', '', 1).isdigit():
            celsius = float(celsius_input)
            fahrenheit = round((celsius * 9/5) + 32, 2)
            print(f"{celsius}°C = {fahrenheit}°F")
        else:
            print("❌ Please enter a valid number.")

    elif choice == '2':
        fahrenheit_input = input("Enter temperature in Fahrenheit: ")
        if fahrenheit_input.replace('.', '', 1).isdigit():
            fahrenheit = float(fahrenheit_input)
            celsius = round((fahrenheit - 32) * 5/9, 2)
            print(f"{fahrenheit}°F = {celsius}°C")
        else:
            print("❌ Please enter a valid number.")

    elif choice == '3':
        print("Returning to Main Menu...")
        break

    else:
        print("❌ Invalid choice. Please select 1, 2, or 3.")
