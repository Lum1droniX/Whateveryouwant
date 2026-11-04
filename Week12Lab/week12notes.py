# Lists: storing multiple values in order
FavGames = ["Halo", "Mario Kart", "Elden Ring"]

# Index a list?
# Indexing a list just means to target a specific value from the list
print(FavGames[0])
print(FavGames[1])
print(FavGames[2])

# Using len() with a list
# We can use len() to find out how many total items are in a list
print(len(FavGames))

# Adding items to a list
# append() adds to the end of the list
# insert() adds an item at a specific position
FavGames.append("Dark Souls")

# Inserting into a list
FavGames.insert(2, "Marvel Rivals")
print(FavGames)

# Common List methods:
# count(), counts how many times a value appears
# remove(), removes a specific item
# sort(), puts the list in a sorted order
# reverse(), flips the current order of the list

FavGames = ["Halo", "Mario Kart", "Elden Ring"]

# Count example
print(FavGames.count("Mario Kart"))

# Remove example
# Removes from left to right
FavGames.remove("Mario Kart")
print(FavGames)

# Sort example
FavGames.sort()
print(FavGames)

# Reverse example
FavGames.reverse()
print(FavGames)

FavGames = ["Halo", "Mario Kart", "Elden Ring"]

# Loop through the items within my list
for Games in FavGames:
    print(Games)

# Dictionaries: Stores labeled information
# A dictionary stores data in key-value pairs

# Make a dictionary that is called PlayerStats
# Dictionary values must be health, mana, level, and gold
# Word: Value
PlayerStats = {
    "Health": 100,
    "Mana": 40,
    "Level": 15,
    "Gold": 25
}

# List vs Dictionaries
# Use a list when order matters and you want a collection of items
# Use a dictionary when labels matter and you want to look things up by name

# Accessing a dictionary?
print(PlayerStats["Health"])

# Add and update dictionary values?
# You can add a new key-value pair by assigning a value to a new key
# You can also update an existing value or increase it
PlayerStats["Strength"] = 15
PlayerStats["Health"] = 200
PlayerStats["Health"] += 50
print(PlayerStats)

# keys() and values():
# keys() show all dictionary keys
# values() show all dictionary values
print(PlayerStats.keys())
print(PlayerStats.values())

# How we can loop through our dictionaries?
# We can loop through the keys, values, or both
# items() is often the most readable way to show everything in a dictionary

# Loop through the keys
for Stats in PlayerStats.keys():
    print(Stats)

# Loop through the values
for Stats in PlayerStats.values():
    print(Stats)

# Loop through both keys and values
for Stats, Values in PlayerStats.items():
    print(Stats, Values)

# Nested Dictionaries
Students = {
    "001": {
        "Name": "Ana",
        "Major": "Programming",
        "Credits": 6
    },

    "002": {
        "Name": "Joe",
        "Major": "Cyber",
        "Credits": 15
    }
}

# Access nested dictionary values?
# To access nested data, go one level at a time
# Similar to file directories
print(Students["001"]["Name"])

# Nested structures can mix lists and dictionaries
# Progams often combine multiple data structures together
# An inner dictionary can contain a list as one of its values

Students = {
    "005": {
        "Name": "Ana",
        "Classes": ["Math", "Hacking", "Linux"],
        "GPA": 2.8
    }
}