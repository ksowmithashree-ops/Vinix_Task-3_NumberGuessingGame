import random
import sqlite3

LEVELS = {"easy": (1, 50, 10), "medium": (1, 100, 7), "hard": (1, 500, 9)}
DB = "scores.db"


def init_db():
    with sqlite3.connect(DB) as con:
        con.execute(
            "CREATE TABLE IF NOT EXISTS scores "
            "(name TEXT, level TEXT, attempts INTEGER)"
        )


def save_score(name, level, attempts):
    with sqlite3.connect(DB) as con:
        con.execute("INSERT INTO scores VALUES (?, ?, ?)", (name, level, attempts))


def show_leaderboard():
    with sqlite3.connect(DB) as con:
        rows = con.execute(
            "SELECT name, level, attempts FROM scores "
            "ORDER BY attempts ASC LIMIT 5"
        ).fetchall()
    print("\n--- Top 5 ---")
    for i, (name, level, attempts) in enumerate(rows, 1):
        print(f"{i}. {name} ({level}) - {attempts} attempts")
    print()


def choose_level():
    while True:
        level = input("Choose level (easy/medium/hard): ").strip().lower()
        if level in LEVELS:
            return level
        print("Invalid level.")


def play():
    level = choose_level()
    low, high, max_attempts = LEVELS[level]
    secret = random.randint(low, high)
    print(f"Guess the number between {low} and {high}. "
          f"You have {max_attempts} attempts.")

    for attempt in range(1, max_attempts + 1):
        try:
            guess = int(input(f"Attempt {attempt}/{max_attempts}: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You won in {attempt} attempts.")
            name = input("Enter your name: ").strip() or "Player"
            save_score(name, level, attempt)
            return
    print(f"Out of attempts! The number was {secret}.")


def main():
    init_db()
    while True:
        play()
        show_leaderboard()
        if input("Play again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
