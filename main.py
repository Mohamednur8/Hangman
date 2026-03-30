import random
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# Hangman ASCII stages
stages = [
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    --------
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    --------
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    --------
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    --------
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    --------
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    --------
    """,
    """
       -----
       |   |
           |
           |
           |
           |
    --------
    """
]

# Word list
words = ["python", "programming", "hangman", "developer", "algorithm", "function", "variable"]

def hangman():
    """Main hangman game function."""
    word = random.choice(words)
    guessed_letters = []
    attempts = 6
    print(Fore.CYAN + "Welcome to Hangman!\n")

    while attempts > 0:
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        print(Fore.YELLOW + display_word.strip())

        if "_" not in display_word:
            print(Fore.GREEN + "🎉 Congratulations! You guessed the word!")
            break

        guess = input(Fore.CYAN + "Guess a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print(Fore.RED + "Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print(Fore.MAGENTA + "You already guessed that letter!")
        elif guess in word:
            print(Fore.GREEN + "✅ Correct!")
            guessed_letters.append(guess)
        else:
            print(Fore.RED + "❌ Wrong!")
            guessed_letters.append(guess)
            attempts -= 1
            print(Fore.RED + f"Attempts left: {attempts}")
            print(Fore.RED + stages[attempts])

    if attempts == 0:
        print(Fore.RED + f"💀 You lost! The word was: {word}")

if __name__ == "__main__":
    # Replay option
    while True:
        hangman()
        replay = input(Fore.CYAN + "Do you want to play again? (y/n): ").lower()
        if replay != "y":
            print(Fore.CYAN + "Thanks for playing! Goodbye!")
            break
