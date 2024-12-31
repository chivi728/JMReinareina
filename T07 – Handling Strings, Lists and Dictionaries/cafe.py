# Program that calculates the value of the cafe items in stock

# List with cafe menu items
menu = ["Black coffee", "Tea", "Orange juice", "Cheese cake"]

#Dictionary with the cafe items in stock
stock = {
    "Black coffee": 15,
    "Tea": 35,
    "Orange juice": 20,
    "Cheese cake": 12
}

#Dictionary with the cafe items price
price = {
    "Black coffee" : 3,
    "Tea": 2,
    "Orange juice": 2.5,
    "Cheese cake": 3.25
}

# Variable to store the total value
total_price = 0

for menu_item in menu: # For lop for the menu and storage in menu_item variable
    total_price += stock[menu_item] * price[menu_item] # Calculate the total value taking  the value of the dictionary
print(f"Total stock worth value is £{total_price}")
