import os

print("Welcome to the terminal calculator.")
print("If you would like to exit at any time please type 'quit'.")
print()
# Accept input for the first number
first_number = int(input("Please input the first number for your equation: "))
print()

# Accept input for the second number
second_number = int(input("Please input the second number for your equation: "))
print()

# Accept input for +-/* and **
arithmetic_symbol = input("Please input '+' '-' '/' '*' '**' to begin the equation: ")
print()

#TODO: Print the equation to solve and then print the answer
print(f"The equation to solve is {first_number} {arithmetic_symbol} {second_number}:")

if arithmetic_symbol == '+':
    print(first_number + second_number)
elif arithmetic_symbol == '-':
    print(first_number - second_number)
elif arithmetic_symbol == '/':
    print(first_number / second_number)
elif arithmetic_symbol == '*':
    print(first_number * second_number)
elif arithmetic_symbol == '**':
    print(first_number ** second_number)

#TODO: Wrap everything in a while loop with ability to do a new equation or exit loop

#TODO: Clear screen after starting new equation