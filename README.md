# Number Guessing Game

A command-line number guessing game built in Python with a persistent leaderboard stored in SQLite.

## Features

- Three difficulty levels (easy, medium, hard)
- Limited attempts per level
- Input validation for non-numeric guesses
- Top 5 leaderboard saved in a local SQLite database
- Play-again loop

## Levels

| Level  | Range  | Attempts |
|--------|--------|----------|
| Easy   | 1-50   | 10       |
| Medium | 1-100  | 7        |
| Hard   | 1-500  | 9        |

## Requirements

- Python 3.8+ (no external packages needed)

## How to Run

```bash
python number_guessing_game.py
```

## Sample Output

```
Choose level (easy/medium/hard): medium
Guess the number between 1 and 100. You have 7 attempts.
Attempt 1/7: 50
Too low!
Attempt 2/7: 75
Too high!
Attempt 3/7: 62
Correct! You won in 3 attempts.
Enter your name: Alex

--- Top 5 ---
1. Alex (medium) - 3 attempts
```

## Tech Used

Python, `random`, `sqlite3`
