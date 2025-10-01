class Flight:
    def __init__(self, flight_number, capacity):
        self.flight_number = flight_number
        self.capacity = capacity
        self.passengers = []

    def add_passenger(self, passenger):
        if len(self.passengers) < self.capacity:
            self.passengers.append(passenger)
            print(f"Passenger {passenger.name} added to flight {self.flight_number}")
        else:
            print("Sorry, the flight is full.")

    def get_available_seats(self):
        return self.capacity - len(self.passengers)


class Passenger:
    def __init__(self, name):
        self.name = name


class BookingSystem:
    def __init__(self):
        self.flights = {}

    def add_flight(self, flight_number, capacity):
        if flight_number not in self.flights:
            self.flights[flight_number] = Flight(flight_number, capacity)
            print(f"Flight {flight_number} added.")
        else:
            print("Flight already exists.")

    def book_seat(self, flight_number, passenger_name):
        if flight_number in self.flights:
            flight = self.flights[flight_number]
            passenger = Passenger(passenger_name)
            if flight.get_available_seats() > 0:
                flight.add_passenger(passenger)
            else:
                print("Sorry, no available seats on this flight.")
        else:
            print("Flight not found.")

# Function to get user input for adding a flight
def add_flight_from_input():
    flight_number = input("Enter flight number: ")
    capacity = int(input("Enter capacity: "))
    booking_system.add_flight(flight_number, capacity)

# Function to get user input for booking a seat
def book_seat_from_input():
    flight_number = input("Enter flight number: ")
    passenger_name = input("Enter passenger name: ")
    booking_system.book_seat(flight_number, passenger_name)

# Example usage
booking_system = BookingSystem()

# Add flights
add_flight_from_input()
add_flight_from_input()

# Book seats
book_seat_from_input()
book_seat_from_input()
book_seat_from_input()
book_seat_from_input()
