# Hayden Fillmore

    # ...
    # ...
    # ...

# ==========

import random

def CardBuilder(CardNumber, CardHouse):

    CardSymbols = {
        "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9", "10": "10",
        "Jack": "J", "Queen": "Q", "King": "K", "Ace": "A", "Spades": "♠", "Hearts": "♥", "Diamonds": "♦", "Clubs": "♣"
    }

    if CardNumber == "10":
        return f""" _________  
¦{CardSymbols[CardNumber]}       ¦ 
¦         ¦ 
¦    {CardSymbols[CardHouse]}    ¦ 
¦         ¦ 
¦       {CardSymbols[CardNumber]}¦ 
 ‾‾‾‾‾‾‾‾‾  """
    else:
        return f""" _________  
¦{CardSymbols[CardNumber]}        ¦ 
¦         ¦ 
¦    {CardSymbols[CardHouse]}    ¦ 
¦         ¦ 
¦        {CardSymbols[CardNumber]}¦ 
 ‾‾‾‾‾‾‾‾‾  """

def CardDraw(Hand, Display):
    
    Card = random.choice(list(CardList.keys()))
    
    House = random.choice(CardList[Card])
    
    if Card in CardList:
        Hand.append(f"{Card} of {House}")
        InPlay.append(f"{Card} of {House}")
        Display.append(CardBuilder(Card, House))
        CardList[Card].remove(House)
    
        if len(CardList[Card]) == 0:
            CardList.pop(Card)
    
        else:
            pass

        return f"{Card.capitalize()} of {House}"

def GameEvaluation(Hand):
    # This function splits the hand into a list of card values and a list of card houses, then evaluates the hand for poker combinations.
    PlayValues = [Card.split()[0] for Card in Hand]
    PlayHouses = [Card.split()[2] for Card in Hand]
    print(PlayValues)
    print(PlayHouses)

    # This section creates a list of unique card values and unique card houses, then checks for flushes and straights.
    UniqueValues = list(set(PlayValues))
    UniqueHouses = list(set(PlayHouses))
    ValueCounts = [PlayValues.count(Card) for Card in UniqueValues]
    HouseCounts = [PlayHouses.count(House) for House in UniqueHouses]

    # This section checks for flushes and straights, and evaluates the hand for poker combinations.
    IsFlush = max(HouseCounts) if max(HouseCounts) >= 5 else False
    FlushHouse = UniqueHouses[HouseCounts.index(max(HouseCounts))] if IsFlush else None
    IsStraight = False
    StraightValues = sorted(list(set(RankValues[Card] for Card in PlayValues)))
    StraightHigh = 0

    for i in range(len(StraightValues) - 4):
        if StraightValues[i + 4] - StraightValues[i] == 4:
            IsStraight = True
            StraightHigh = StraightValues[i + 4]

    if IsFlush and IsStraight:
        if StraightHigh == 14:
            print(f"You have a royal flush!")
            return "RoyalFlush", FlushHouse
        else:
            print(f"You have a straight flush!")
            return "StraightFlush", FlushHouse

    elif 4 in ValueCounts:
        FourOfAKindValue = UniqueValues[ValueCounts.index(4)]
        print(f"You have four of a kind!")
        return "FourOfAKind", FourOfAKindValue

    elif (3 in ValueCounts and 2 in ValueCounts) or ValueCounts.count(3) >= 2:
        ThreeOfAKindValue = UniqueValues[ValueCounts.index(3)]
        print(f"You have a full house!")
        return "FullHouse", ThreeOfAKindValue

    elif IsFlush:
        print(f"You have a flush!")
        return "Flush", FlushHouse

    elif IsStraight:
        print(f"You have a straight!")
        return "Straight", StraightHigh

    elif 3 in ValueCounts:
        ThreeOfAKindValue = UniqueValues[ValueCounts.index(3)]
        print(f"You have three of a kind!")
        return "ThreeOfAKind", ThreeOfAKindValue

    elif ValueCounts.count(2) >= 2:
        PairValues = [UniqueValues[i] for i in range(len(ValueCounts)) if ValueCounts[i] == 2]

        if len(PairValues) > 2:
            PairValues = sorted(PairValues[:2], reverse = True)

        print(f"You have a two pair!")
        return "TwoPair", PairValues

    elif 2 in ValueCounts:
        PairValue = UniqueValues[ValueCounts.index(2)]
        print(f"You have a pair of {PairValue}s!")
        return "Pair", PairValue

    else:
        HighCardValue = max(RankValues[Card] for Card in PlayValues)
        HighCardName = [Card for Card in PlayValues if RankValues[Card] == HighCardValue][0]
        print(f"You have a high card of {HighCardName}!")
        return "HighCard", HighCardName

# ==========

TableDisplay = []
InPlay = []

PlayerList = [{"Name": "Dealer", "Balance": 0, "Hand": [], "IsPlayer": False},
              {"Name": "Player", "Balance": 500, "Hand": [], "IsPlayer": True},
              {"Name": "NPC1", "Balance": 500, "Hand": [], "IsPlayer": False},
              {"Name": "NPC2", "Balance": 500, "Hand": [], "IsPlayer": False}]

CardList = {
    "Ace": ["Spades", "Clubs", "Diamonds", "Hearts"], "King": ["Spades", "Clubs", "Diamonds", "Hearts"],
    "Queen": ["Spades", "Clubs", "Diamonds", "Hearts"], "Jack": ["Spades", "Clubs", "Diamonds", "Hearts"],
    "10": ["Spades", "Clubs", "Diamonds", "Hearts"], "9": ["Spades", "Clubs", "Diamonds", "Hearts"],
    "8": ["Spades", "Clubs", "Diamonds", "Hearts"], "7": ["Spades", "Clubs", "Diamonds", "Hearts"],
    "6": ["Spades", "Clubs", "Diamonds", "Hearts"], "5": ["Spades", "Clubs", "Diamonds", "Hearts"],
    "4": ["Spades", "Clubs", "Diamonds", "Hearts"], "3": ["Spades", "Clubs", "Diamonds", "Hearts"],
    "2": ["Spades", "Clubs", "Diamonds", "Hearts"]
}

RankValues = {
    "Ace": 14, "King": 13, "Queen": 12, "Jack": 11, "10": 10, "9": 9, 
    "8": 8, "7": 7, "6": 6, "5": 5, "4": 4, "3": 3, "2": 2,
}
        
# ==========

# Initial Pocket
CardDraw(PlayerList[1]["Hand"], TableDisplay)
CardDraw(PlayerList[1]["Hand"], TableDisplay)

for Player in PlayerList:
    CardDraw(Player["Hand"], [])
    CardDraw(Player["Hand"], [])

TableDisplay.append(f"""      |       
      |       
      |       
      |       
      |       
      |       
      |       """)

CardDraw(PlayerList[0]["Hand"], TableDisplay)
CardDraw(PlayerList[0]["Hand"], TableDisplay)

for Hand in zip(*(Hand.splitlines() for Hand in TableDisplay)):
    print('  '.join(Hand))

print(f"Your starting hand is a {PlayerList[1]["Hand"][0]} and {PlayerList[1]["Hand"][1]}")
print(f"The round starts with a {PlayerList[0]["Hand"][0]} and {PlayerList[0]["Hand"][1]}")

Folds = [False] * (len(PlayerList))
Pot = [0]
RoundBets = [0, 0, 0, 0]

for i in range (4):

    RaiseValue = 0

    if PlayerList[i]["IsPlayer"] == True:
        PlayerChoice = input("Would you like to CHECK, CALL, RAISE, or FOLD?> ").upper()

        if PlayerChoice == "RAISE":
            RaiseChoice = int(input("How much will you raise?> "))
            try:
                if RaiseChoice > 0:
                    print("You raised!")
                    RaiseValue += RaiseChoice
                    Pot.append(RaiseChoice)

                    print(Pot)
                    

                else:
                    print("--==<{ Raises can't be negative! }>==--")

            except TypeError:
                print("--==<{ Raises must be intergers! }>==--")

        elif PlayerChoice == "CALL":
            print("You called!")
            ...

        elif PlayerChoice == "CHECK":
            print("You checked!")
            ...

        elif PlayerChoice == "FOLD":
            print("You folded!")

        else:
            print("--==<{ Invalid input! }>==--")
            PlayerChoice = input("Would you like to CHECK, CALL, RAISE, or FOLD?> ").upper()

    if PlayerList[i]["IsPlayer"] == False:
        ...