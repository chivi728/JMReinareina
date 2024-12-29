
# Get the number of nights
hotel_nights = input("Enter your the number of nights you will stay with us: ")

# Check the user has entered a value
while not hotel_nights.isdigit():
    hotel_nights = input("Enter your the number of nights you will stay with us: ")
number_nights = int(hotel_nights)

car_rental_duration = input("Enter number of your car rental duration in days: ")

# Check the user has entered a value
while not car_rental_duration.isdigit():
    car_rental_duration = input("Enter number of your car rental duration in days: ")
car_rental_days = int(car_rental_duration)

# List with the fly options
flight_destination = ["Rome", "New York", "Oslo"]
print("Please choose one of our destination: ")
option = 0

#Print flight options
for flight in flight_destination:
    option += 1
    print(f"{flight} destination press {option}")

flight_option = input("Enter your option 1,2 or 3: ")
price = 0

# Check the user has entered a value between 1 and 3
while not flight_option.isdigit()  or int(flight_option) not in range (1, 4):
    #print("Please enter a number between 1 and 3.")
    flight_option = input("Enter your option 1, 2, or 3: ")
person_option = flight_option

# Function to calculate the flight price according to the user's flight option
def plane_cost(person_option):
    if person_option == '1':
       price = 100
    elif person_option == '2':
        price = 200
    else:
        price = 300
    return price

# Function to calculate the price of the accommodation taking the number og nights
def hotel_cost(number_nights):
    price_per_night = 45
    total_acommodation = price_per_night * number_nights
    return total_acommodation

# Function to calculate the price of the price of car rental taking a number of days
def car_rental_cost(car_rental_days):
    price_per_day = 15
    total_car_rental = price_per_day * car_rental_days
    return total_car_rental

# Function to calculate the total price
def total_cost (person_option, number_nights,car_rental_days):
    total_cost = plane_cost(person_option) + hotel_cost(number_nights) +car_rental_cost(car_rental_days)
    return total_cost

# Printing the total cost by calling the tota_cost function
print(f"The total price of your flight is £{plane_cost(person_option)},  the accommodation  cost is £{hotel_cost(number_nights)}, the price for you car is £{car_rental_cost(car_rental_days)}, "
      f"and the total is  £{total_cost(person_option,number_nights,car_rental_days)}, thanks")
