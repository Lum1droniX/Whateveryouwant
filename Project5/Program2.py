# Hayden Fillmore

    # This program is meant to recreate a very simple battle system, featuring a standard turn based system.
    # It will include a health system and a damage system as I'm keeping it simple this time around.
    # There will only be one enemy to defeat, but I plan on making its health pool very large and damage relatively low.
    # Possibly looking at implementing a difficulty system within the function (It worked :D).

# ==========

import random
import time

# This is the function that I will call to assign the difficulty of the simulator.
def GameEngine(Difficulty):

    # This while loop runs until either the player's health or the Boss's health drops below 0.
    while BossStats["Health"] > 0 and PlayerStats["Health"] > 0:

        # Each of these if/elif statements assigns their respecive variables based on the input for the Difficulty arguement.
        if Difficulty == "EASY":
        
            PlayerStats["Attack"] = random.randint(5, 10)
            PlayerStats["Special"]["PowerSwing"]["Attack"] = random.randint(35, 50)
            PlayerStats["Special"]["Heal"]["HealValue"] = random.randint(40, 50)
            StaminaRegen = random.randint(4, 5)
            BlockReduction = 0.75
            BossStats["Attack"] = random.randint(10, 15)

        elif Difficulty == "NORMAL":
            
            PlayerStats["Attack"] = random.randint(5, 10)
            PlayerStats["Special"]["PowerSwing"]["Attack"] = random.randint(35, 50)
            PlayerStats["Special"]["Heal"]["HealValue"] = random.randint(40, 50)
            StaminaRegen = random.randint(4, 5)
            BlockReduction = 0.5
            BossStats["Attack"] = random.randint(10, 15)

        elif Difficulty == "HARD":

            PlayerStats["Attack"] = random.randint(5, 10)
            PlayerStats["Special"]["PowerSwing"]["Attack"] = random.randint(35, 50)
            PlayerStats["Special"]["Heal"]["HealValue"] = random.randint(40, 50)
            StaminaRegen = random.randint(4, 5)
            BlockReduction = 0.5
            BossStats["Attack"] = random.randint(15, 20)

        # This is the Player's health and stamina information, along with the list of possible moves and the input for their desired move.
        print(f"\n=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
        print(f"\n        --==<  Health: {PlayerStats["Health"]}  |  Stamina: {PlayerStats["Stamina"]}  >==--")
        print("Would you like to ATTACK, BLOCK, use a SPECIAL move, or FLEE?")
        PlayerInput = input("> ").upper()

        # Each of these if/elif statements checks the user's input, then runs the respective code for that move.
        if PlayerInput == "ATTACK":

            # This block removes the Boss's health based on the amount on damage done, then confirms this to the player. 
            BossStats["Health"] -= PlayerStats["Attack"]
            print(f"\nYou delt {PlayerStats['Attack']} points of damage!")

            # This checks if the Boss's health drops below zero, then plays the victory sequence.
            if BossStats["Health"] < 0:

                time.sleep(0.5)
                print("\nThe Boss has been defeated!\n")
                time.sleep(0.5)
                print("=-=-=-=-=-=-=-=-=-=-=")
                print("       You WIN!      ")
                print("=-=-=-=-=-=-=-=-=-=-=")
                break

            # This shows the Boss's new health, then subtracts the Boss's damage from the player health and shows the player's new health.
            print(f"The Boss is left with {BossStats["Health"]} points of health!")
            time.sleep(0.5)
            PlayerStats["Health"] -= BossStats["Attack"]
            print(f"\nYou've been hit for {BossStats["Attack"]} points of damage!")

            # This checks if the Player's health drops below zero, then plays the loss sequence.
            if PlayerStats["Health"] < 0:
                
                time.sleep(0.5)
                print("\nYou have been slain!\n")
                time.sleep(0.5)
                print("=-=-=-=-=-=-=-=-=-=-=")
                print("      You LOSE!      ")
                print("=-=-=-=-=-=-=-=-=-=-=")
                break

            time.sleep(0.5)
            continue

        elif PlayerInput == "BLOCK":

            # This increases the player's stamina when blocking by the value assigned to the StaminaRegen varible.
            PlayerStats["Stamina"] += StaminaRegen

            # This serves as a soft cap for the stamina bar.
            if PlayerStats["Stamina"] > 50:
                PlayerStats["Stamina"] = 50

            # This confirms the player's actions, then subtracts the Boss's damage from the player health and shows the player's new health.
            print(f"\nYou blocked the oncoming attack and restored {StaminaRegen} stamina!")
            time.sleep(1)
            PlayerStats["Health"] -= (BossStats["Attack"] * BlockReduction)
            print(f"\nYou've been hit for {BossStats["Attack"] * BlockReduction} points of damage!")

            # This checks if the Player's health drops below zero, then plays the loss sequence.
            if PlayerStats["Health"] < 0:

                time.sleep(0.5)
                print("\nYou have been slain!\n")
                time.sleep(0.5)
                print("=-=-=-=-=-=-=-=-=-=-=")
                print("      You LOSE!      ")
                print("=-=-=-=-=-=-=-=-=-=-=")
                break

            time.sleep(0.5)
            continue

        elif PlayerInput == "SPECIAL":

            # This loop serves as the submenu for the SPECIAL action, containing the functionality for the Power Swing and Self Heal actions.
            while True:

                # This is the display for the submenu, containing the action data for each of the moves mentioned above and the user's input choice.
                print(f"\n==--  Power Swing: 35 - 50  |  Stamina: {PlayerStats["Special"]["PowerSwing"]["StaminaDrain"]}")
                print(f"==--   Self Heal : 40 - 50  |  Stamina: {PlayerStats["Special"]["Heal"]["StaminaDrain"]}")
                print("Would you like to HEAL, POWERSWING, or EXIT?")
                SpecialInput = input ("> ").upper()

                # This checks the user's input choice and compares its stamina cost to the user's current stamina, only running if it's greater than it.
                if SpecialInput == "HEAL" and PlayerStats["Stamina"] >= PlayerStats["Special"]["Heal"]["StaminaDrain"]:

                    # This increases the player's health by the value assigned to the Heal action's HealValue.
                    PlayerStats["Health"] += PlayerStats["Special"]["Heal"]["HealValue"]

                    if PlayerStats["Health"] > 100:

                        PlayerStats["Health"] = 100

                    # This reduces the player's stamina by the value addined to the Heal action's StaminaDrain, then subtracts the Boss's damage from the player health and shows the player's new health.
                    PlayerStats["Stamina"] -= PlayerStats["Special"]["Heal"]["StaminaDrain"]
                    print(f"\nYou restored {PlayerStats["Special"]["Heal"]["HealValue"]} points of health!")
                    time.sleep(0.5)
                    PlayerStats["Health"] -= BossStats["Attack"]
                    print(f"\nYou've been hit for {BossStats["Attack"]} points of damage!")

                    # This checks if the Player's health drops below zero, then plays the loss sequence.
                    if PlayerStats["Health"] < 0:

                        time.sleep(0.5)
                        print("\nYou have been slain!\n")
                        time.sleep(0.5)
                        print("=-=-=-=-=-=-=-=-=-=-=")
                        print("      You LOSE!      ")
                        print("=-=-=-=-=-=-=-=-=-=-=")
                        break

                    time.sleep(0.5)
                    break

                # This checks the user's input choice and compares its stamina cost to the user's current stamina, only running if it's greater than it.
                elif SpecialInput == "POWERSWING" and PlayerStats["Stamina"] >= PlayerStats["Special"]["PowerSwing"]["StaminaDrain"]:

                    # This decreases the Boss's health by the Attack value set for Power Swing, then decreases the player's stamina by its Stamina Drain value.
                    BossStats["Health"] -= PlayerStats["Special"]["PowerSwing"]["Attack"]
                    PlayerStats["Stamina"] -= PlayerStats["Special"]["PowerSwing"]["StaminaDrain"]
                    print(f"\nYou delt an astounding {PlayerStats["Special"]["PowerSwing"]["Attack"]} points of damage!")

                    # This checks if the Boss's health drops below zero, then plays the victory sequence
                    if BossStats["Health"] < 0:

                        time.sleep(0.5)
                        print("\nThe Boss has been defeated!\n")
                        time.sleep(0.5)
                        print("=-=-=-=-=-=-=-=-=-=-=")
                        print("       You WIN!      ")
                        print("=-=-=-=-=-=-=-=-=-=-=")
                        break

                    # This shows the Boss's new health, then subtracts the Boss's damage from the player health and shows the player's new health.
                    print(f"The Boss is left with {BossStats["Health"]} points of health!")
                    time.sleep(1)
                    PlayerStats["Health"] -= BossStats["Attack"]
                    print(f"\nYou've been hit for {BossStats["Attack"]} points of damage!")

                    # This checks if the Player's health drops below zero, then plays the loss sequence.
                    if PlayerStats["Health"] < 0:

                        time.sleep(0.5)
                        print("\nYou have been slain!\n")
                        time.sleep(0.5)
                        print("=-=-=-=-=-=-=-=-=-=-=")
                        print("      You LOSE!      ")
                        print("=-=-=-=-=-=-=-=-=-=-=")
                        break

                    time.sleep(0.5)
                    break

                # This brings the user back to the previous menu by breaking the while loop.
                elif SpecialInput == "EXIT":

                    break

                # This else statement prevents the user from entering an invalid input.
                else:

                    print("--==<{ Invalid Input! }>==--")

        elif PlayerInput == "FLEE":

            # This just plays the loss sequence since you ran away :P
            print(f"\nYou fled the battle with {PlayerStats['Health']} points of health!\n")
            time.sleep(0.5)
            print("=-=-=-=-=-=-=-=-=-=-=")
            print("      You LOSE!      ")
            print("=-=-=-=-=-=-=-=-=-=-=")
            break

        # This else statement prevents the user from entering an invalid input.
        else:

            print("--==<{ Invalid Input! }>==--")

# This dictionary is what assigns the Player's stats such as health, stamina, etc.
PlayerStats = {
    "Health": 100,
    "Stamina": 50,
    "Attack": ...,
    "Special": {"PowerSwing": {"Attack": ..., "StaminaDrain": 20}, "Heal": {"HealValue": ..., "StaminaDrain": 10}}
}

# This dictionary is what assigns the Boss's stat of health, as the attack stat is assigned in the function.
BossStats = {
    "Health": 300,
    "Attack": 0,
}

# This is the starting menu which shows the available difficulties for the player to select.
print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
print("Welcome to my battle simulator!")
print("To start, please select a gamemode (EASY, NORMAL, HARD)")

# This while loop is what reads the user's input, then assigns the player's stats to their according difficulties.
while True:

    DifficultyInput = input("> ").upper()

    if DifficultyInput == "EASY":

        PlayerStats["Special"]["PowerSwing"]["StaminaDrain"] = 15
        PlayerStats["Special"]["Heal"]["StaminaDrain"] = 5
        GameEngine(DifficultyInput)
        break

    if DifficultyInput == "NORMAL":

        GameEngine(DifficultyInput)
        break

    if DifficultyInput == "HARD":

        BossStats["Health"] = 400
        PlayerStats["Special"]["PowerSwing"]["StaminaDrain"] = 25
        GameEngine(DifficultyInput)
        break

    # This else statement prevents the user from entering an invalid input.
    else:
        print("--==<{ Invalid Input! }")