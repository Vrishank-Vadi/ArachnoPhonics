# ArachnoPhonics

## Description
ArachnoPhonics is a word guessing game made in Python. The player guesses letters to reveal a hidden word before the spider is fully drawn.

The project uses multiple Python files, functions, lists, loops, file reading, and ASCII art.

## How to Run
Open `main.py` in the sandbox and click Run.

Enter your name, then guess one letter at a time.

## Features
- Loads words from `words.txt`
- Chooses a random secret word
- Hides unguessed letters with underscores
- Tracks correct and incorrect guesses
- Prevents duplicate guesses from counting again
- Rejects invalid input
- Draws a new spider stage after each wrong guess
- Detects wins and losses
- Lets the player replay
- Tracks a score across rounds

## Scoring
- Win: +10 points
- Loss: -5 points

## Next Steps
- Add difficulty levels
- Add hints
- Add word categories
- Save high scores to a file