
import random

WORDS = [
    "PYTHON", "COMPUTER", "DEVELOPER",
    "PROGRAMMING", "KEYBOARD", "SCIENCE",
    "TECHNOLOGY", "HANGMAN"
]

HANGMAN = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]


def play_hangman():

    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\n" + "=" * 35)
    print("       WELCOME TO HANGMAN")
    print("=" * 35)
    print("Guess the hidden word!")
    print("You have 6 incorrect attempts.\n")

    while wrong_guesses < max_attempts:

        print(HANGMAN[wrong_guesses])

        # Display hidden word
        display = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )

        print("WORD:", display)
        print("GUESSED LETTERS:", " ".join(sorted(guessed_letters)))
        print("ATTEMPTS LEFT:", max_attempts - wrong_guesses)

        # Victory condition
        if all(letter in guessed_letters for letter in secret_word):
            print("\n" + "=" * 35)
            print("       CONGRATULATIONS!")
            print("          YOU WON!")
            print("=" * 35)
            print("Correct word:", secret_word)
            return

        guess = input("\nEnter a letter: ").strip().upper()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter!")
            continue

        # Duplicate prevention
        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")

    # Defeat screen
    print(HANGMAN[wrong_guesses])

    print("\n" + "=" * 35)
    print("          GAME OVER!")
    print("       BETTER LUCK NEXT TIME!")
    print("=" * 35)
    print("The correct word was:", secret_word)


if __name__ == "__main__":
    play_hangman()
