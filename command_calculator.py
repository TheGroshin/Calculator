import os
import sys

# Flag for while loop
flag = True

while flag == True:
    print("Welcome to the terminal calculator!")
    print("If you would like to exit at any time please type 'quit'.")
    print()

# Accept input for the first number
    first_number = input("Please input the first number for your equation: ")
    if first_number == 'quit':
        print()
        print("Now exiting program.")
        sys.exit()
    print()

# Accept input for +-/* and **
    arithmetic_symbol = input("Please input '+' '-' '/' '*' '**' to begin the equation: ")
    if arithmetic_symbol == 'quit':
        print()
        print("Now exiting program.")
        sys.exit()
    print()

# Accept input for the second number
    second_number = input("Please input the second number for your equation: ")
    if second_number == 'quit':
        print()
        print("Now exiting program.")
        sys.exit()
    print()


# Print the equation to solve and then print the answer
    print(f"The equation to solve is {first_number} {arithmetic_symbol} {second_number}:")

    if arithmetic_symbol == '+':
        print(int(first_number) + int(second_number))
    elif arithmetic_symbol == '-':
        print(int(first_number) - int(second_number))
    elif arithmetic_symbol == '/':
        print(int(first_number) / int(second_number))
    elif arithmetic_symbol == '*':
        print(int(first_number) * int(second_number))
    elif arithmetic_symbol == '**':
        print(int(first_number) ** int(second_number))

    print()
    restart_program = input("Would you like to do another equation? 'Y' for yes, 'N' for no: ")

    if restart_program == 'Y':
        os.system('cls' if os.name == 'nt' else 'clear')
        continue
    elif restart_program == 'N':
        print()
        print("Now exiting program.")
        sys.exit()