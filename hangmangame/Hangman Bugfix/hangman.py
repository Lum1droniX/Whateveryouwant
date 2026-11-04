import random
import time
#
# Everett
# Nikki
# Hayden
# Francisco
# Amy
# Derek
#
#There are currently several (12) problems with this program. Some are "Logic problems" and some are random.
#These problems can range from code, to typos, to strings/input errors.
#Add all of your names to this program as a comment before one of your uploads.
def choose_word():
    with open("hangmangame/Hangman Bugfix/wordlist.txt", "r") as file:
        word_list = file.read().split() #is it splitlines or split?...
    return random.choice(word_list)

def displayword(word, guessed_letters):
    
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"
    return display_word

def hangman():
    word = choose_word()
    guessed_letters = []
    tries = 6

    while tries > 0:
        display_word = displayword(word, guessed_letters)
        print(display_word)
        print(f"Guessed letters: {', '.join(guessed_letters)}")
        print(f"Tries left: {tries}")

        if display_word == word:
                print(f"Congratulations! You guessed the word: {word}")
                break
        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter.")
        elif guess == word:
            print(f"Congratulations! You guessed the word: {word} correctly!")
            
        elif guess in word:
            guessed_letters.append(guess)
            
        else:
            guessed_letters.append(guess)
            tries -= 1
            if tries == 0:
                print("You're out of tries. The word was: " + word)
                break

print("Welcome to my Hangman Game!")
print("You have 6 tries to win the game!")
print("Good luck.")
time.sleep(3)
hangman()

# Mistake 1 is importing a function instead of its module
# Mistake 2 is a type when importing the time module
# Mistake 3 is trying to open the file through file name instead of relative path
# Mistake 4 is using .splitline() instead of .split()
# Mistake 5 is including the concatenated "randomword" in the random.choice()
# Mistake 6 is the display_word variable is calling the function with no parameters
# Mistake 7 is the final print in hangman() concatenating a string instead of the word variable
# Mistake 8 is subtracting 2 tries instead of 1
# Mistake 9 is making the lose condition greater than 0 instead of equal to 0
# Mistake 10 is the victory condition being equal to a string instead of the word variable
# Mistake 11 is printing "You already guessed that letter." for all tries less than 0
# Mistake 12 is the print function outside the else block is redundant