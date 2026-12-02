import datetime

# Function to read data from a file and return it as a list of lines
def read_file(filename):
    file = open(filename, 'r')
    lines = []
    for line in file:
        lines.append(line.strip())
    file.close()
    return lines

# Function to write a list of lines to a file
def write_file(filename, lines):
    file = open(filename, 'w')
    for line in lines:
        file.write(line + '\n')
    file.close()

# Function to list all available cars
def list_available_cars():
    vehicles = read_file('vehicles.txt')
    rented_data = read_file('rentedVehicles.txt')
    
    rented_vehicles = []
    for line in rented_data:
        rented_vehicles.append(line.split(",")[0])
    
    print("\nAvailable Cars:")
    for vehicle in vehicles:
        details = vehicle.split(',')
        plate_number = details[0]
        if plate_number not in rented_vehicles:
            print(vehicle)

# Function to add a new customer to customers.txt
def add_customer(birthdate, first_name, last_name, email):
    new_customer = birthdate + "," + first_name + "," + last_name + "," + email
    file = open("customers.txt", "a")
    file.write(new_customer + '\n')
    file.close()

# Function to rent a car to a customer
def rent_car():
    list_available_cars()
    plate_number = input("\nEnter the plate number of the car to rent:\n").strip()
    birthdate = input("Enter customer's birthdate (dd/mm/yyyy):\n").strip()

    customers = read_file('customers.txt')
    customer_exists = False
    for customer in customers:
        if birthdate in customer:
            customer_exists = True
            break

    if not customer_exists:
        print("New customer! Please provide additional information.")
        first_name = input("First Name: ").strip()
        last_name = input("Last Name: ").strip()
        email = input("Email: ").strip()
        add_customer(birthdate, first_name, last_name, email)

    rental_time = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    new_rental = plate_number + "," + birthdate + "," + rental_time
    file = open("rentedVehicles.txt", "a")
    file.write(new_rental + '\n')
    file.close()

    print("Car " + plate_number + " successfully rented to " + birthdate + ".")

# Function to return a car
def return_car():
    rented_vehicles = read_file('rentedVehicles.txt')
    plate_number = input("Enter the plate number of the car being returned:\n").strip()
    birthdate = input("Enter customer's birthdate (dd/mm/yyyy):\n").strip()

    rental = None
    for line in rented_vehicles:
        if line.startswith(plate_number + "," + birthdate):
            rental = line
            break

    if rental is None:
        print("No matching rental found.")
        return

    start_date_str = rental.split(",")[2]
    start_date = datetime.datetime.strptime(start_date_str, "%d/%m/%Y %H:%M")
    end_date = datetime.datetime.now()
    rental_days = (end_date - start_date).days + 1  # Counting each starting day as a rental day

    vehicles = read_file('vehicles.txt')
    daily_rate = None
    for vehicle in vehicles:
        if vehicle.startswith(plate_number):
            daily_rate = int(vehicle.split(",")[2])
            break

    total_price = rental_days * daily_rate

    new_transaction = (
        plate_number + "," + birthdate + "," + start_date_str + "," +
        end_date.strftime("%d/%m/%Y %H:%M") + "," + str(rental_days) + "," + f"{total_price:.2f}"
    )
    file = open("transActions.txt", "a")
    file.write(new_transaction + '\n')
    file.close()

    # Remove returned rental from rentedVehicles.txt
    updated_rented_vehicles = []
    for line in rented_vehicles:
        if line != rental:
            updated_rented_vehicles.append(line)
    write_file('rentedVehicles.txt', updated_rented_vehicles)

    print("Car " + plate_number + " returned. Total price: €" + f"{total_price:.2f}")

# Function to calculate total earnings
def count_money():
    transactions = read_file('transActions.txt')
    total = 0
    for transaction in transactions:
        total += float(transaction.split(",")[-1])
    print("Total earnings from all transactions: €" + f"{total:.2f}")

# Main menu for user to navigate the system
def main():
    while True:
        print("\nCar Rental Management System")
        print("1. List available cars")
        print("2. Rent a car")
        print("3. Return a car")
        print("4. Count the money")
        print("5. Exit")

        choice = input("Choose an option:\n").strip()

        if choice == "1":
            list_available_cars()
        elif choice == "2":
            rent_car()
        elif choice == "3":
            return_car()
        elif choice == "4":
            count_money()
        elif choice == "5":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice, please select a valid option.")

main()
