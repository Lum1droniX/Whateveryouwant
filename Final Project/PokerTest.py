# Hayden Fillmore

    # ...
    # ...
    # ...

# ==========

import random

PlayerHand = []
DealerHand = []
PotValue = 0
Balance = 1000

CardList = {
    "ACE": {"CardValue": 14, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "KING": {"CardValue": 13, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "QUEEN": {"CardValue": 12, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "JACK": {"CardValue": 11, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "10": {"CardValue": 10, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "9": {"CardValue": 9, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "8": {"CardValue": 8, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "7": {"CardValue": 7, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "6": {"CardValue": 6, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "5": {"CardValue": 5, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "4": {"CardValue": 4, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "3": {"CardValue": 3, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "2": {"CardValue": 2, "CardCount": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
}

def CardDraw(Hand):
    Card = str(random.choice(list(CardList.keys())))
    House = str(random.choice(CardList[Card]["CardHouse"]))
    if Card in CardList:
        list.remove("CardHouse") if House == "CardHouse" else Hand.append(f"{Card} of {House}")
        CardList[Card]["CardCount"] -= 1
        print(f"{Card.capitalize()} of {House}")

def BetChoices(BetSelection):
    if BetSelection == "CHECK":
        print("You checked!")
    elif BetSelection == "RAISE":
        RaiseValue = input("How much would you like to raise?> ")
        while RaiseValue.isdigit() != True:
            print("--==<{ Invalid Input! }>==--")
            RaiseValue = input("How much would you like to raise?> ")
        print(f"You raised {RaiseValue}!") 
    elif BetSelection == "FOLD":
        print("You folded!")

# Initial Pocket
Card1 = CardDraw(PlayerHand)
Card2 = CardDraw(PlayerHand)
print(f"Your starting hand is a {Card1} and a {Card2}")
WagerInput1 = input("Would you like to CHECK, RAISE, or FOLD?> ").upper()
BetChoices(WagerInput1)

# Round 1
if WagerInput1 != "FOLD":
    CardDraw(PlayerHand)
    WagerInput2 = input("Would you like to CHECK, RAISE, or FOLD?> ").upper()
    BetChoices(WagerInput2)
else:
    print("You already folded!")

# Round 2
if WagerInput1 != "FOLD":
    print("You already folded!")
elif WagerInput2 != "FOLD":
    CardDraw(PlayerHand)
    WagerInput3 = input("Would you like to CHECK, RAISE, or FOLD?> ").upper()
    BetChoices(WagerInput3)
else:
    print("You already folded!")

# Round 3
if WagerInput1 != "FOLD":
    print("You already folded!")
elif WagerInput2 != "FOLD":
    print("You already folded!")
elif WagerInput3 != "FOLD":
    CardDraw(PlayerHand)
    WagerInput4 = input("Would you like to CHECK, RAISE, or FOLD?> ").upper()
    BetChoices(WagerInput4)
else:
    print("You already folded!")
