"""Hangman Game """

import random

WORDS = [
    "python", "keyboard", "internet", "program", "variable",
    "function", "computer", "developer", "algorithm", "software",
    "database", "network", "monitor", "browser", "compiler",
]
MAX_WRONG = 6

# Simple ASCII stages: index = number of wrong guesses
STAGES = [
    "\n  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
]


def show_word(word, guessed):
    """Return the word with unguessed letters hidden, e.g. 'p _ t h _ n'."""
    display = []
    for letter in word:
        if letter in guessed:
            display.append(letter)
        else:
            display.append("_")
    return " ".join(display)


def play():
    word = random.choice(WORDS)
    guessed = []   # every letter the player has tried
    wrong = 0      # number of incorrect guesses

    print("=== HANGMAN ===")
    print(f"Guess the word, one letter at a time. You can miss {MAX_WRONG} times.")

    while wrong < MAX_WRONG:
        print(STAGES[wrong])
        print("\nWord:", show_word(word, guessed))
        print("Guessed:", " ".join(guessed) if guessed else "-")
        print(f"Wrong guesses left: {MAX_WRONG - wrong}")

        guess = input("\nEnter a letter: ").strip().lower()

        # Validate the input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter (a-z).")
            continue
        if guess in guessed:
            print(f"You already guessed '{guess}'. Try another.")
            continue

        guessed.append(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            wrong += 1
            print(f"Sorry, '{guess}' is not in the word.")

        # Win check: every letter of the word has been guessed
        if all(letter in guessed for letter in word):
            print("\nWord:", show_word(word, guessed))
            print(f"\nCongratulations, you won! The word was '{word}'.")
            return

    # Loop ended because wrong == MAX_WRONG
    print(STAGES[MAX_WRONG])
    print(f"\nGame over! The word was '{word}'.")


def main():
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()