class FlightNotFoundError(Exception):
    pass

class SeatsUnavailableError(Exception):
    pass

def read_flights_from_file(filename):
    flights = {}
    file = None
    try:
        file = open(filename, 'r')
        for line in file:
            parts = line.strip().split()
            if len(parts) == 3:
                flight_number = parts[0]
                available_seats = int(parts[1])
                price = float(parts[2])
                flights[flight_number] = {
                    'available_seats': available_seats,
                    'price': price
                }
        return flights
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return {}
    finally:
        if file:
            file.close()


def book_flight(flights):
    try:
        flight_no = input("Enter flight number: ").strip()
        if flight_no not in flights:
            raise FlightNotFoundError(f"Flight '{flight_no}' not found.")

        try:
            num_tickets = int(input("Enter number of tickets to book: "))
            if num_tickets > flights[flight_no]['available_seats']:
                raise SeatsUnavailableError(f"Only {flights[flight_no]['available_seats']} seats available.")
            
            total_cost = num_tickets * flights[flight_no]['price']
            
            # This line may raise ZeroDivisionError if num_tickets == 0
            discount_per_ticket = total_cost / num_tickets

            print("\n--- Booking Successful ---")
            print(f"Flight Number     : {flight_no}")
            print(f"Available Seats   : {flights[flight_no]['available_seats']}")
            print(f"Price per Ticket  : ₹{flights[flight_no]['price']}")
            print(f"Tickets Booked    : {num_tickets}")
            print(f"Total Cost        : ₹{total_cost}")
            print(f"Discount per Ticket: ₹{discount_per_ticket:.2f}")

        except ValueError:
            print("Invalid input! Please enter a valid number of tickets.")
        except SeatsUnavailableError as e:
            print(e)
        except ZeroDivisionError:
            print("Cannot calculate discount per ticket: number of tickets is 0.")

    except FlightNotFoundError as e:
        print(e)

try:
    flights = read_flights_from_file('/home/shouvik/Desktop/PythonTraining/flight.txt')
    if flights:
        book_flight(flights)
except Exception as e:
    print("An unexpected error occurred:", e)

