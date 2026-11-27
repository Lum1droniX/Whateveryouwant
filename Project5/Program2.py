# Hayden Fillmore

    # This program is meant to recreate a very simple battle system, featuring a standard turn based system.
    # It will include a health system and a damage system as I'm keeping it simple this time around.
    # There will only be one enemy to defeat, but I plan on making its health pool very large and damage relatively low.
    # Possibly looking at implementing a difficulty system within the function.

# ==========

import random
import time

PlayerStats = {
    "Health": 100,
    "Stamina": 50,
    "Attack": 0,
    "Special": {"PowerSwing": {"Attack": 0, "StaminaDrain": 20}, "Heal": {"HealValue": 0, "StaminaDrain": 10}}
}

BossStats = {
    "Health": 300,
    "Attack": 0,
}

def GameEngine():

    while BossStats["Health"] > 0 and PlayerStats["Health"] > 0:

        PlayerStats["Attack"] = random.randint(5, 10)
        PlayerStats["Special"]["PowerSwing"]["Attack"] = random.randint(35, 50)
        PlayerStats["Special"]["Heal"]["HealValue"] = random.randint(40, 50)
        StaminaRegen = random.randint(4, 5)
        BlockReduction = 0.5
        BossStats["Attack"] = random.randint(10, 15)

        print(f"\n      --==<  Health: {PlayerStats["Health"]}  |  Stamina: {PlayerStats["Stamina"]}  >==--")
        print("Would you like to ATTACK, BLOCK, or use a SPECIAL move?")
        PlayerInput = input("> ").upper()

        if PlayerInput == "ATTACK":
            BossStats["Health"] -= PlayerStats["Attack"]
            print(f"\nYou delt {PlayerStats['Attack']} points of damage!")
            print(f"The Boss is left with {BossStats["Health"]} points of health!")
            time.sleep(1)
            PlayerStats["Health"] -= BossStats["Attack"]
            print(f"\nYou've been hit for {BossStats["Attack"]} points of damage!")
            time.sleep(0.5)
            continue
        elif PlayerInput == "BLOCK":
            PlayerStats["Stamina"] += StaminaRegen
            print(f"\nYou blocked the oncoming attack and restored {StaminaRegen} stamina!")
            time.sleep(1)
            PlayerStats["Health"] -= (BossStats["Attack"] * BlockReduction)
            print(f"\nYou've been hit for {BossStats["Attack"] * BlockReduction} points of damage!")
            time.sleep(0.5)
            continue
        elif PlayerInput == "SPECIAL":
            while True:
                print(f"\n==--  Power Swing: 35 - 50  |  Stamina: {PlayerStats["Special"]["PowerSwing"]["StaminaDrain"]}")
                print(f"==--   Self Heal : 30 - 40  |  Stamina: {PlayerStats["Special"]["Heal"]["StaminaDrain"]}")
                print("Would you like to HEAL or use POWERSWING?")
                SpecialInput = input ("> ").upper()
                if SpecialInput == "HEAL":
                    PlayerStats["Health"] += PlayerStats["Special"]["Heal"]["HealValue"]
                    PlayerStats["Stamina"] -= PlayerStats["Special"]["Heal"]["StaminaDrain"]
                    print(f"\nYou restored {PlayerStats["Special"]["Heal"]["HealValue"]} points of health!")
                    time.sleep(1)
                    PlayerStats["Health"] -= BossStats["Attack"]
                    print(f"\nYou've been hit for {BossStats["Attack"]} points of damage!")
                    time.sleep(0.5)
                    break
                elif SpecialInput == "POWERSWING":
                    BossStats["Health"] -= PlayerStats["Special"]["PowerSwing"]["Attack"]
                    PlayerStats["Stamina"] -= PlayerStats["Special"]["PowerSwing"]["StaminaDrain"]
                    print(f"\nYou delt an astounding {PlayerStats["Special"]["PowerSwing"]["Attack"]} points of damage!")
                    print(f"The Boss is left with {BossStats["Health"]} points of health!")
                    time.sleep(1)
                    PlayerStats["Health"] -= BossStats["Attack"]
                    print(f"\nYou've been hit for {BossStats["Attack"]} points of damage!")
                    time.sleep(0.5)
                    break
                else:
                    print("--==<{ Invalid Input! }>==--")
        else:
            print("--==<{ Invalid Input! }>==--")

GameEngine()