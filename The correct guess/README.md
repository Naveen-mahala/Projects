# Number Guessing Game

A simple Python-based number guessing game where the player tries to guess a randomly generated number between 1 and 100.

## Description

This is a console-based game where:
- The computer generates a random number between 1 and 100
- The player enters their guesses
- The game provides feedback ("Too low" or "Too high") to help guide the player
- The game tracks the number of attempts made
- When the correct number is guessed, the game displays the result and total attempts

## Features

- Random number generation (1-100 range)
- Real-time feedback on guesses
- Attempt counter
- Simple and intuitive gameplay
- No external dependencies (uses only Python standard library)

## How to Play

1. Run the game using Python
2. Enter your guess when prompted
3. Follow the hints ("Too low" or "Too high") to narrow down your guess
4. Keep guessing until you find the correct number
5. See how many attempts it took you to win!

## Requirements

- Python 3.x (no additional packages required)

## How to Run

1. Make sure you have Python installed on your system
2. Navigate to the project directory
3. Run the game:
   ```
   python main.py
   ```

## Example Gameplay

```
Enter your guess: 50
Too high
Enter your guess: 25
Too low
Enter your guess: 37
Too high
Enter your guess: 31
You guessed the number 31 in 3 attempts
```

## Files

- `main.py` - The main game logic and user interface

## Future Enhancements

Potential improvements that could be added:
- Multiple difficulty levels (different number ranges)
- High score tracking
- Time limits
- Multiple rounds
- GUI interface 