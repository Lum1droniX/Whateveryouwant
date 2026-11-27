# Hayden Fillmore

    # This program is a "Get to know me" simulator that saves the user's name and answers to a file in the same format they're presented with.
    # I plan on utilizing a list in this program that stores the user's responses in order, the reassigns those answers to their respective questions in the file
    # Once the simulator is complete, a summary is printed in the terminal where the user is prompted to either save their choices, or update an existing answer.

# ==========

# This is the function that is called each time the user changes their selections.
# The Summary variable will also serve as the written output to the GetToKnowYou.txt file.
def FinalPrompt():
    Summary = (f"Your name is {UserSelections[0]}"
    f"\nYour favorite color is {UserSelections[1]}, you enjoy eating {UserSelections[2]}, and you enjoy {UserSelections[3]} as a hobby."
    f"\nYou're currently persuing {UserSelections[4]} at the College of Southern Idaho."
    f"\nYour favorite game genre is {UserSelections[5]}, with your favorite game in that genre being {UserSelections[6]}.\n")

    print(f"\n{Summary}\nDoes this all look correct (Y/N)?")
    return Summary

# These are the lists the assignment calls for. The first stores the user's responses while the second list contains the questions asked by the program.
UserSelections = []
Questions = ["Before we start, what is your name?", "Now for the real questions!\n1. What is your favorite color?", "2. What is your favorite food?", "3. What is your main hobby?", "4. What is your major?", "5. If you had to pick a favorite game genre, what would it be?", "6. In said genre, what game would be your favorite?"]

# This is just the introduction to the program
print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
print('Welcome to my "Get to know me" simulator!')
print("When you're ready, enter START to receive your questions...")
EnterPrompt = input("> ").upper()

# This while loop ensures that the user can only enter the program if they respond with "ENTER".
while True:
    if EnterPrompt == "START":
        break
    else:
        print("--==<{ Invalid input! }>==--")
        EnterPrompt = input("> ").upper()

# This for loop pulls questions from the question list, the prompts the user for a response. That response is appended to the UserSelections list for future use.
for Question in Questions:
    Question = print(f"\n{Question}")
    Response = input("> ").title()
    UserSelections.append(Response)

# This loop calls the FinalPrompt() function to show the user's inputs, then asks for a confirmation whether or not the information is accurate/
while True:

    UserSummary = FinalPrompt()
    Affirmation = input("> ").upper()

    # If the input is accurate, then the FinalPrompt() function's last result is saved to the GetToKnowYou.txt file.
    if Affirmation == "YES" or Affirmation == "Y":
        print("\nThanks for your input! Look forward to talking with you!")
        with open("Project5/GetToKnowYou.txt", "a") as File:
            File.write(f"{UserSummary}\n")
        break

    # If the input is inaccurate, then the following while loop asks what question was wrong.
    elif Affirmation == "NO" or Affirmation == "N":
        while True:
            print("\nWhat needs to be changed (NAME, 1 - 6, or EXIT)?")
            ChangeOption = input("> ").upper()
            if ChangeOption == "NAME":
                print(f"\n{Questions[0]}")
                Replacement = input("> ").title()                                   # If the name is wrong, then the original value is removed and the new input is inserted at [0].
                UserSelections.remove(UserSelections[0])
                UserSelections.insert(0, Replacement)
                break
            elif ChangeOption == "EXIT":                                            # If the user wishes to exit, responding as such break the loop.
                break
            elif ChangeOption.isdigit() and int(ChangeOption) in range(1, 7):
                print(f"\n{Questions[int(ChangeOption)]}")
                Replacement = input("> ").title()                                   # If a number question is wrong, then the original value is removed and the new input is inseted at the respective number.
                UserSelections.remove(UserSelections[int(ChangeOption)])
                UserSelections.insert(int(ChangeOption), Replacement)
                break
            else:
                print("\n--==<{ Invalid input! }>==--")                             # If none of the above conditions are met, then the user is reprompted to select what needed changed.

    # If neither YES or NO is input, then the user is reprompted to select if the information is accurate.
    else:
        print("\n--==<{ Invalid input! }>==--")
        Affirmation = input("> ").upper()