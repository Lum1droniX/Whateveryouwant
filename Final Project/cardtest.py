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
 ‾‾‾‾‾‾‾‾‾ """
    else:
        return f""" _________ 
¦{CardSymbols[CardNumber]}        ¦
¦         ¦
¦    {CardSymbols[CardHouse]}    ¦
¦         ¦
¦        {CardSymbols[CardNumber]}¦
 ‾‾‾‾‾‾‾‾‾ """