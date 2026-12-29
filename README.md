# Number Guessing Game & Word Counter

A beginner-friendly Python command-line project containing two tools:

1. A number guessing game with an attempt limit, score, and replay option.
2. A text-file word counter that displays the ten most common words.

## Requirements

- Python 3.10 or newer
- VS Code, IDLE, or another Python editor
- No external packages are needed. The project uses Python's standard library.

## Project files

- `project2.py` — complete Python program.
- `sample.txt` — sample text file for testing the word counter.
- `README.md` — project instructions and details.

## How to run

Open a terminal in this folder and run:

```bash
python project2.py
```

If your system uses `python3`, run:

```bash
python3 project2.py
```

## Main menu

```text
1. Play Number Guessing Game
2. Count Words in a Text File
3. Quit
```

## 1. Number Guessing Game

- The computer selects a random number between 1 and 100.
- The player gets 7 valid attempts.
- The program displays `Too high` or `Too low` after an incorrect guess.
- The player receives 100 points for a correct guess on the first attempt.
- Each wrong guess reduces the score by 10 points.
- The score cannot go below 0.
- If the player does not guess correctly within 7 attempts, the score is 0.
- The program asks whether the player wants to play again and keeps the best score for the current game session.

Invalid entries (text, decimals, or numbers outside 1–100) are rejected and do not use an attempt.

## 2. Word Counter

- Enter a text file path when prompted.
- Press Enter to use the included `sample.txt`.
- The program reads the file using UTF-8 encoding.
- It converts text to lowercase and removes standard English punctuation.
- It counts words using `collections.Counter`.
- It displays the total word count, number of unique words, and the top 10 most common words.
- If the file is missing or cannot be read, a helpful message is displayed.

You can replace the contents of `sample.txt` with your own text. You can also enter another text file path.

## Example word-count output

For the included `sample.txt`, the report should show:

```text
Total words : 20
Unique words: 9

Top 10 most common words
Word                   Count
----------------------------
the                        3
cat                        3
a                          2
happy                      2
mat                        2
sat                        1
little                     1
on                         1
was                        1
```

## Testing checklist

1. Start the game and enter a valid guess.
2. Enter letters instead of a number; the program should ask again.
3. Enter a decimal or a number outside 1–100; it should reject the input.
4. Use all 7 attempts; the game should reveal the secret number.
5. Choose to play again and check that a new round starts.
6. Run the word counter with the default `sample.txt`.
7. Enter a file name that does not exist; the program should show a helpful message.
8. Test with an empty text file; the program should report zero words.
9. Enter an invalid main-menu choice; the program should display an error message.
10. Choose option 3 to quit.

## Scoring rule

The starting score is 100. Every wrong valid guess reduces the score by 10 points. A correct guess on the first attempt earns 100 points; a correct guess after 3 wrong guesses earns 70 points. A round that reaches the attempt limit without a correct guess earns 0 points.

## Note

Very common words such as “the” and “and” may appear at the top of the frequency report. This is expected because the program counts every word and does not remove common words (stop words).
