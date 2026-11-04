# Lists Section:

ShoppingCart = ["Eggs", "Milk", "Bread", "Moldy Cheese", "Paper Towels"]

print(len(ShoppingCart))
print(ShoppingCart[3])
ShoppingCart.append("Soda")
ShoppingCart.insert(2, "Soup")

print(ShoppingCart.count("Eggs"))
ShoppingCart.remove("Moldy Cheese")
print(ShoppingCart)
ShoppingCart.sort()
print(ShoppingCart)
ShoppingCart.reverse()
print(ShoppingCart)

# ==========

# Dictionaries Section:

Inventory = {
    "Eggs": 12, 
    "Milk": 8,
    "Bread": 20,
    "Paper Towels": 4,
}

print(Inventory["Bread"])
Inventory["Soda"] = 6
Inventory["Paper Towels"] = 0
print(Inventory.keys())
print(Inventory.values())

for Names in Inventory.keys():
    print(Names)

for Stock in Inventory.values():
    print(Stock)

for Names, Stock in Inventory.items():
    print(f"{Names}: {Stock}")

Customers = {
    "001": {
        "Name": "Danny",
        "Cart Size": 3,
        "Cart Items": ["Eggs", "Milk", "Bread"],
        "Cart Cost": 20,
    },

    "002": {
        "Name": "Eliza",
        "Cart Size": 6,
        "Cart Items": ["Eggs", "Milk", "Bread", "Cheese", "Soda", "Cutlery"],
        "Cart Cost": 50,
    }
}

print(Customers["001"]["Cart Items"])
print(Customers["002"]["Cart Cost"])
print(Customers["001"]["Name"])

# ==========

# Reflection:

    # My main takeaway was understanding the different methods used in the both of them and practicing using both lists and dictionaries.
    # I already figured most of the material in this lab out for my previous projects, but I still find it to be good practice.
    # The one thing going through my mind right now is how I could possibly use a dictionary to make sure my card game projects can't pull more than 4 of a given card.
    # I am fairly confident that I will be using a dictionary in my final project as I plan on tackling Texas Hold-em Poker next.