# Number Guessing Game
# This program generates a random number and lets the user guess it
# The game provides feedback and tracks the number of attempts

import random

# Generate a random number between 1 and 100 (inclusive)
n = random.randint(1, 100)

# Initialize variables
a = -1  # User's guess (initialized to -1 to ensure it doesn't match the random number)
count = 0  # Counter to track number of attempts

# Main game loop - continues until user guesses correctly
while a != n:
    # Get user input and convert to integer
    a = int(input("Enter your guess: "))
    
    # Check if guess is too low
    if a < n:
        print("Too low")
        count += 1  # Increment attempt counter
    
    # Check if guess is too high
    elif a > n:
        print("Too high")
        count += 1  # Increment attempt counter
    
    # If neither too low nor too high, it must be correct
    # The loop will exit and we'll print the success message

# Display the final result with the correct number and total attempts
print(f"You guessed the number {n} in {count} attempts")
    