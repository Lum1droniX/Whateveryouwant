# Hayden Fillmore

    # ...
    # ...
    # ...

# ==========

import random

InPlay = []
DealerHand = []
PlayerHand = []
NPCHand1 = []
NPCHand2 = []
NPCHand3 = []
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
        InPlay.append(f"{Card} of {House}")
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
    # This function splits the hand into a list of card values and a list of card houses, then evaluates the hand for poker combinations.
    PlayValues = [Card.split()[0] for Card in Hand]
    PlayHouses = [Card.split()[2] for Card in Hand]

    print(PlayValues)
    print(PlayHouses)

    # This function evaluates the cards in play (e.g., pairs, straights, flushes, etc.) based on PlayValues and PlayHouses, no matter the final hand's size.
    for Card in PlayValues:
        if PlayValues.count(Card) == 2:
            print(f"You have a pair of {Card}s!")
            return "Pair", Card
        elif PlayValues.count(Card) == 3:
            print(f"You have three of a kind!")
            return "ThreeOfAKind", Card
        elif PlayValues.count(Card) == 4:
            print(f"You have four of a kind!")
            return "FourOfAKind", Card
        elif CardList[Card]["CardValue"] in range(2, 14) and PlayValues.count(Card) == 1:
            if PlayValues == ["10", "JACK", "QUEEN", "KING", "ACE"] and PlayHouses.count(PlayHouses[0]) == 5:
                print(f"You have a royal flush!")
                return "RoyalFlush", Card
            for i in range(len(PlayValues) - 1):
                if CardList[PlayValues[i + 1]]["CardValue"] - CardList[PlayValues[i]]["CardValue"] == 1:
                    if PlayHouses.count(PlayHouses[0]) == 5:
                        print(f"You have a straight flush!")
                        return "StraightFlush", PlayHouses[0]
                else:
                    pass
            if PlayHouses.count(PlayHouses[0]) == 5:
                print(f"You have a flush!")
                return "Flush", PlayHouses[0]
        else:
            pass
        


# ==========

# Initial Pocket
PlayerCard1 = CardDraw(PlayerHand)
PlayerCard2 = CardDraw(PlayerHand)
DealerCard1 = CardDraw(DealerHand)
DealerCard2 = CardDraw(DealerHand)
print(f"Your starting hand is a {PlayerCard1} and {PlayerCard2}")
print(f"The round starts with a {DealerCard1} and {DealerCard2}")
print(PlayerHand)
print(DealerHand)
WagerInput1 = input("Would you like to CHECK, RAISE, or FOLD?> ").upper()
BetChoices(WagerInput1)

# Round 1
if WagerInput1 != "FOLD":
    DealerCard3 = CardDraw(DealerHand)
    print(f"The Dealer drew a {DealerCard3}")
    print(PlayerHand)
    print(DealerHand)
    WagerInput2 = input("Would you like to CHECK, RAISE, or FOLD?> ").upper()
    BetChoices(WagerInput2)
        
    # Round 2
    if WagerInput2 != "FOLD":
        DealerCard4 = CardDraw(DealerHand)
        print(f"The Dealer drew a {DealerCard4}")
        print(PlayerHand)
        print(DealerHand)
        WagerInput3 = input("Would you like to CHECK, RAISE, or FOLD?> ").upper()
        BetChoices(WagerInput3)

        # Round 3
        if WagerInput3 != "FOLD":
            DealerCard5 = CardDraw(DealerHand)
            print(f"The round finishes with a {DealerCard5}")
            print(PlayerHand)
            print(DealerHand)
            print(GameEvaluation(InPlay))