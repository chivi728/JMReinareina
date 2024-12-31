# Program that calculate the value of the cafe items in stock

# List with cofe menu items
menu = ["Black coffe", "Tea", "Orange juice", "Cheese cake"]

#Dictionary with the cafe items in stock
stock = {
    "Black coffe" : 15,
    "Tea": 35,
    "Orange juice": 20,
    "Cheese cake": 12
}

#Dictionary with the cafe items price
price = {
    "Black coffe" : 3,
    "Tea": 2,
    "Orange juice": 2.5,
    "Cheese cake": 3.25
}

# Variable to storage the total value
total_price = 0

for menu_item in menu: # For lop for the menu and storage in menu_item variable
    total_price += stock[menu_item] * price[menu_item] # Calculate the total value taking  the second value of the dictionary
print(f"Total stock worth value is £{total_price}")
