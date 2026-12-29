"""
Project 02: Number Guessing Game & Word Counter

A beginner-friendly command-line program with:
1. A number guessing game.
2. A text-file word frequency counter.
"""

import random
import string
from collections import Counter


# Game settings
LOWER_LIMIT = 1
UPPER_LIMIT = 100
MAX_ATTEMPTS = 7
STARTING_SCORE = 100
POINTS_LOST_PER_WRONG_GUESS = 10


# Read and validate a whole-number guess.
def read_guess():
    while True:
        raw_value = input(
            f"Enter a whole number from {LOWER_LIMIT} to {UPPER_LIMIT}: "
        ).strip()

        try:
            guess = int(raw_value)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if not LOWER_LIMIT <= guess <= UPPER_LIMIT:
            print(f"Please enter a number between {LOWER_LIMIT} and {UPPER_LIMIT}.")
            continue

        return guess


# Run one round of the number guessing game.
def play_one_round():
    secret_number = random.randint(LOWER_LIMIT, UPPER_LIMIT)
    attempts_used = 0
    wrong_guesses = 0

    print(f"\nI have selected a number between {LOWER_LIMIT} and {UPPER_LIMIT}.")
    print(f"You have {MAX_ATTEMPTS} valid attempts to guess it.")

    while attempts_used < MAX_ATTEMPTS:
        guess = read_guess()
        attempts_used += 1

        if guess == secret_number:
            score = max(
                0,
                STARTING_SCORE - wrong_guesses * POINTS_LOST_PER_WRONG_GUESS
            )
            print(f"Correct! You guessed the number in {attempts_used} attempt(s).")
            print(f"Your score: {score}")
            return score

        wrong_guesses += 1

        if guess > secret_number:
            print("Too high!")
        else:
            print("Too low!")

        remaining = MAX_ATTEMPTS - attempts_used
        if remaining > 0:
            print(f"Attempts remaining: {remaining}")

    print(f"\nGame over! The secret number was {secret_number}.")
    print("Your score: 0")
    return 0


# Play again while the user answers yes.
def play_game():
    best_score = 0

    while True:
        current_score = play_one_round()

        if current_score > best_score:
            best_score = current_score

        print(f"Best score so far: {best_score}")
        replay = input("\nWould you like to play again? (y/n): ").strip().lower()

        while replay not in ("y", "yes", "n", "no"):
            replay = input("Please enter y or n: ").strip().lower()

        if replay in ("n", "no"):
            print("Thanks for playing!")
            break


# Read a text file, remove punctuation, and count its words.
def count_words(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()
    except FileNotFoundError:
        print(f"File not found: {path}")
        print("Check the file name and make sure the file is in the project folder.")
        return None
    except OSError as error:
        print(f"Could not read the file: {error}")
        return None

    cleaned_text = text.translate(str.maketrans("", "", string.punctuation))
    words = cleaned_text.split()
    return Counter(words)


# Display total words, unique words, and the ten most common words.
def run_word_counter():
    path = input("Enter text file path (press Enter for sample.txt): ").strip()
    if not path:
        path = "sample.txt"

    counts = count_words(path)

    if counts is None:
        return

    total_words = sum(counts.values())
    unique_words = len(counts)

    print("\n--- Word Count Report ---")
    print(f"Total words : {total_words}")
    print(f"Unique words: {unique_words}")

    if not counts:
        print("The file is empty or contains no words.")
        return

    print("\nTop 10 most common words")
    print(f"{'Word':<20}{'Count':>8}")
    print("-" * 28)

    for word, frequency in counts.most_common(10):
        print(f"{word:<20}{frequency:>8}")


# Main menu combines the game and word counter.
def main():
    while True:
        print("\n===== Number Guessing Game & Word Counter =====")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a Text File")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            play_game()
        elif choice == "2":
            run_word_counter()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
