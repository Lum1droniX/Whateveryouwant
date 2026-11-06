# Hayden Fillmore

    # This project is meant to be a modification of my original calculator program.
    # This version of the program is only capable of standard operations since I tried importing math module for more complex calculations, but it ended up causing problems.
    # I'm planning on using a function to hold the operation logic, then using a while loop to allow for an indefinite amount of numbers/operators.
    # I plan on obtaining the calculation values by finding the numbers around the operators to serve as Number1 and Number2.
    # Ran into an UnboundLocalError when making the ScanEquation() function, so VSCode recommended I make CalculationList a global variable to fix it.

# ==========

print("================================")
print("The following code was made to upgrade my original calculator:")
print("")
print("This calculator is capable of the following operations:")
print("Addition (+), Subtraction (-), Multiplication (*), Division (/), and Exponents (^)")
print("")
print("To use the calculator, simply input your desired calculation in the following format:")
print("Number Operator Number Operator ...")
print("")
print("For example:")
print("2 + 2 * 2")
print("================================")
print("")

# This block is what allows the user to input their desired calculation, and then splits it into a list of values.
Calculation = input("What is your equation? ").upper()
print("")
print("================================")
print("")

CalculationList = Calculation.split()

# This function scans the equation input for the operations assigned in the Calculator() function, then scans the numbers on the left and right for the math logic.
def ScanEquation(Operators):
    global CalculationList

    EquationList = []
    i = 0

    # This loop checks to see if the number in front of 'i' is an operator while staying within the equation, then performs the math with the adjacent values based on that operator.
    while i < len(CalculationList):
        if i + 1 < len(CalculationList) and CalculationList[i + 1] in Operators:
            Number1 = CalculationList[i]
            Operator = CalculationList[i + 1]
            Number2 = CalculationList[i + 2]
            if Operator == "+":
                EquationList.append(float(Number1) + float(Number2))
            elif Operator == "-":
                EquationList.append(float(Number1) - float(Number2))
            elif Operator == "*":
                EquationList.append(float(Number1) * float(Number2))
            elif Operator == "/":
                EquationList.append(float(Number1) / float(Number2))
            elif Operator == "^":
                EquationList.append(float(Number1) ** float(Number2))
            i += 3
        else:
            EquationList.append(CalculationList[i])
            i += 1

    CalculationList = EquationList

# This function serves as the order of operations, only proceeding to the next operator once the previous calculations are completed.
def Calculator():
    while "^" in CalculationList:
        ScanEquation(["^"])
    while "*" in CalculationList or "/" in CalculationList:
        ScanEquation(["*", "/"])
    while "+" in CalculationList or "-" in CalculationList:
        ScanEquation(["+", "-"])

    print(f"The result of {Calculation} is {CalculationList[0]}")

Calculator()
print("")

# This is just to confirm whether or not the user wants to save their calculation data.
SavePrompt = input("Would you like to save this calculation? (Y/N) > ").upper()
print("")

# This checks to see if the user responded yes, then writes the calculation to the file.
if SavePrompt == "Y":
    with open("Project4/PreviousCalculations.txt", "a") as File:
        File.write(f"{Calculation} = {CalculationList[0]}\n")
        print("Your Calculation has been saved to PreviousCalculations.txt")
else:
    print("Your Calculation has not been saved.")