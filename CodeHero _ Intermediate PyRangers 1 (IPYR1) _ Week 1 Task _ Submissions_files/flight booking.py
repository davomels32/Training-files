# Flight Booking System with Flight Names

# Sample database of flights
flights = {
    "FL001": {
        "name": "Arik Air 101",
        "destination": "Lagos",
        "seats": 5,
        "booked": 0
    },
    "FL002": {
        "name": "Air Peace Express",
        "destination": "Abuja",
        "seats": 3,
        "booked": 0
    },
    "FL003": {
        "name": "Dana Air Connect",
        "destination": "Kano",
        "seats": 2,
        "booked": 0
    }
}

# Store passenger bookings
passenger_bookings = []

def show_flights():
    print("\nAvailable Flights:")
    for code, info in flights.items():
        seats_left = info["seats"] - info["booked"]
        print(f"{code} - {info['name']} | Destination: {info['destination']} | Seats Left: {seats_left}")

def book_flight():
    name = input("\nEnter passenger name: ")
    show_flights()
    selected = input("Enter flight code to book: ").upper()

    # Validation
    if selected in flights:
        flight = flights[selected]
        if flight["booked"] < flight["seats"]:
            flight["booked"] += 1
            passenger_bookings.append({"name": name, "flight": selected})
            print(f"✅ Booking confirmed for {name} on {flight['name']} to {flight['destination']}.")
        else:
            print("❌ Sorry, no seats available on this flight.")
    else:
        print("❌ Invalid flight code. Please try again.")

def view_bookings():
    print("\nAll Bookings:")
    if not passenger_bookings:
        print("No bookings yet.")
    else:
        for booking in passenger_bookings:
            flight_code = booking["flight"]
            flight = flights[flight_code]
            print(f"{booking['name']} - {flight['name']} to {flight['destination']}")

def main():
    while True:
        print("\n--- Flight Booking System ---")
        print("1. View Flights")
        print("2. Book a Flight")
        print("3. View Bookings")
        print("4. Exit")
        choice = input("Choose an option (1-4): ")

        if choice == "1":
            show_flights()
        elif choice == "2":
            book_flight()
        elif choice == "3":
            view_bookings()
        elif choice == "4":
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-4.")

# Run the program
main()
