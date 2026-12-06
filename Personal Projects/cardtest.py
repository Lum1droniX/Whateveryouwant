def CardBuilder(CardNumber, CardHouse, TopOutline = '_', BottomOutline = '‾', SideOutline = '¦'):

    CardSymbols = {
        "1": "1", "2": "2", "3": "3", "4": "4", "5": "5", "6": "6", "7": "7", "8": "8", "9": "9", "10": "10",
        "Jack": "J", "Queen": "Q", "King": "K", "Ace": "A", "Spades": "♠", "Hearts": "♥", "Diamonds": "♦", "Clubs": "♣"
    }

    if CardNumber == "10":
        return f"{" "}{TopOutline * 9} \n{SideOutline}{CardSymbols[CardNumber]}{' ' * 7}{SideOutline}  \n{SideOutline}{' ' * 9}{SideOutline} \n{SideOutline}{' ' * 4}{CardSymbols[CardHouse]}{' ' * 4}{SideOutline} \n{SideOutline}{' ' * 9}{SideOutline} \n{SideOutline}{' ' * 7}{CardSymbols[CardNumber]}{SideOutline} \n{" "}{BottomOutline * 9}"
    else:
        return f"{" "}{TopOutline * 9} \n{SideOutline}{CardSymbols[CardNumber]}{' ' * 8}{SideOutline}  \n{SideOutline}{' ' * 9}{SideOutline} \n{SideOutline}{' ' * 4}{CardSymbols[CardHouse]}{' ' * 4}{SideOutline} \n{SideOutline}{' ' * 9}{SideOutline} \n{SideOutline}{' ' * 8}{CardSymbols[CardNumber]}{SideOutline} \n{" "}{BottomOutline * 9}"