# Hayden Fillmore

    # This program is meant to be a recreation of New York Times's most popular game, Wordle.
    # The logic will be very similar to the Hangman bugfix, but I will still need to track letter position for "present in word"
    # As for the random word, I believe I found the entire Wordle database on GitHub so I copied it into its own .txt file :D
    # Here's the GitHub link I got the words from: https://github.com/tabatkins/wordle-list/blob/main/words
    # Realized once I got to the GuessEval() logic that it's not going to work without color identifiers, so I did some research.
    # Ended up stumbling upon the Colorama module from this YouTube video (https://www.youtube.com/watch?v=u51Zjlnui4Y), so I installed/imported it using the link in the description.

# ==========

import random                                       # This module is used to grant access to the function necessary for grabbing a random word from WordleList.txt
from colorama import Back, Fore                     # This module is used to grant access to the background colors necessary to indicate the letters' positions.

# This function reads each line in the WordleList.txt file, pulls a random line, then strips that line down to its text for the Wordle() function.
def RandomWord():
    with open("Project4/WordleList.txt", "r") as File:
        Words = File.readlines()
        ChooseWord = random.choice(Words)
    return ChooseWord.strip()

# This function is used to evaluate the player's guess, returning the necessary background colors based on the letters positions.
def GuessEval(SecretWord, Guess):

    # This block creates a 5 slot list to hold the colored tiles and a dictionary to handle duplicate letters.
    Result = [""] * 5
    SecretLetters = {}

    # This loop fills the dictionary with the total number of each letter present in the random word.
    for Letters in SecretWord:
        SecretLetters[Letters] = SecretLetters.get(Letters, 0) + 1

    # This loop checks to see if the guess matches the secret word, then updates the tracking guide to green and removes the letter from the dictionary.
    for i in range(5):
        if Guess[i] == SecretWord[i]:
            Result[i] = (f"{Back.GREEN}{Fore.BLACK}{Guess[i].upper()}{Fore.RESET}{Back.RESET}")
            SecretLetters[Guess[i]] -= 1

    # This loop checks the remaining slots for misplaced or incorrect letters, then sets them to yellow if the letter is present or grey if it isn't.
    for i in range(5):
        if Result[i] != "":
            continue
        Letters = Guess[i]
        if Letters in SecretLetters and SecretLetters[Letters] > 0:
            Result[i] = (f"{Back.YELLOW}{Fore.BLACK}{Letters.upper()}{Fore.RESET}{Back.RESET}")
            SecretLetters[Letters] -= 1
        else:
            Result[i] = (f"{Letters.upper()}")

    return " ".join(Result)

# This function sets the game up with inputs, turns, and the win/loss system.
def Wordle():
    Word = RandomWord().lower()
    Attempts = 6
    print(f"Your random word is: {Word}")

    # This loop holds the main gameplay, looping until the player runs out of attempts.
    while Attempts > 0:
        print(f"Attempts Left: {Attempts}")
        Guess = input("Enter your 5-letter word> ")

        if len(Guess) != 5 or not Guess.isalpha():
            print("--==<{ Guess must be a 5-letter word! }>==--")
            continue

        FeedbackRow = GuessEval(Word, Guess)
        print(f"-> {FeedbackRow}\n")

        if Guess == Word:
            print(f"Congrats! You guessed the word {Word} in {7 - Attempts} attempts!")
            return

        Attempts -= 1

    print(f"You lose! The correct word was: {Word.upper()}")

Wordle()