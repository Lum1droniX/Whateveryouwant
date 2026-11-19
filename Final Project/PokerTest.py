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
    "ACE": {"CardValue": 14, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "KING": {"CardValue": 13, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "QUEEN": {"CardValue": 12, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "JACK": {"CardValue": 11, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "10": {"CardValue": 10, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "9": {"CardValue": 9, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "8": {"CardValue": 8, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "7": {"CardValue": 7, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "6": {"CardValue": 6, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "5": {"CardValue": 5, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "4": {"CardValue": 4, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "3": {"CardValue": 3, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
    "2": {"CardValue": 2, "CardHouse": ["Spades", "Clubs", "Diamonds", "Hearts"]},
}

# ==========

def CardDraw(Hand):
    global Card
    global House
    Card = random.choice(list(CardList.keys()))
    House = random.choice(CardList[Card]["CardHouse"])
    if Card in CardList:
        Hand.append(f"{Card} of {House}")
        CardList[Card]["CardHouse"].remove(House)
        if len(CardList[Card]["CardHouse"]) == 0:
            CardList.pop(Card)
        else:
            pass
        print(CardList[Card]["CardHouse"])
        return f"{Card.capitalize()} of {House}"

def BetChoices(BetSelection):
    if BetSelection == "CHECK":
        print("\nYou checked!\n")
    elif BetSelection == "RAISE":
        RaiseValue = input("\nHow much would you like to raise?> ")
        while RaiseValue.isdigit() != True:
            print("--==<{ Invalid Input! }>==--")
            RaiseValue = input("\nHow much would you like to raise?> ")
        print(f"You raised {RaiseValue}!\n") 
    elif BetSelection == "FOLD":
        print("\nYou folded!\n")

def GameEvaluation(Hand):
    pass

# ==========

# Initial Pocket
PlayerCard1 = CardDraw(PlayerHand)
PlayerCard2 = CardDraw(PlayerHand)
print(f"Your starting cards are {PlayerCard1} and {PlayerCard2}")
print(PlayerHand)
WagerInput1 = input("Would you like to CHECK, RAISE, or FOLD?> ").upper()
BetChoices(WagerInput1)

# Round 1
if WagerInput1 != "FOLD":
    PlayerCard3 = CardDraw(PlayerHand)
    print(f"You drew a {PlayerCard3}")
    print(PlayerHand)
    WagerInput2 = input("Would you like to CHECK, RAISE, or FOLD?> ").upper()
    BetChoices(WagerInput2)
        
    # Round 2
    if WagerInput2 != "FOLD":
        PlayerCard4 = CardDraw(PlayerHand)
        print(f"You drew a {PlayerCard4}")
        print(PlayerHand)
        WagerInput3 = input("Would you like to CHECK, RAISE, or FOLD?> ").upper()
        BetChoices(WagerInput3)

        # Round 3
        if WagerInput3 != "FOLD":
            PlayerCard5 = CardDraw(PlayerHand)
            print(f"You drew a {PlayerCard5}")
            print(PlayerHand)
            GameEvaluation(PlayerHand)