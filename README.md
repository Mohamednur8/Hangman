# Hangman

## Overview

A command-line version of the classic Hangman word game, written in Python. The computer picks a secret word and the player guesses it one letter at a time before running out of lives.

![Hangman being played in the terminal](screenshot.png)

## Features

* Random word chosen from a built-in word list
* 6 lives, with an ASCII-art hangman that builds up after each wrong guess
* Coloured output for correct guesses, wrong guesses and warnings (using `colorama`)
* Checks input: only single letters are accepted
* Warns you if you guess the same letter twice
* Option to play again at the end of each game

## How to Run

You need **Python 3** installed.

1. Clone the repository:

   ```bash
   git clone https://github.com/Mohamednur8/Hangman.git
   cd Hangman
   ```

2. Install the one dependency:

   ```bash
   pip install colorama
   ```

3. Start the game:

   ```bash
   python main.py
   ```

   (On macOS or Linux you may need `python3 main.py`.)

## How to Play

1. The hidden word is shown as underscores, one for each letter.
2. Type a letter and press Enter.
3. Correct letters appear in the word. Wrong letters cost you a life and add to the hangman drawing.
4. Guess the whole word before you run out of lives to win.
5. At the end, type `y` to play again or `n` to quit.

## Technologies Used

* **Python**
* `random` module
* `colorama` library for coloured terminal text
* Loops, lists, functions and conditional statements
* Input validation

## Skills Demonstrated

* Python programming
* Game logic and state tracking
* Handling and validating user input
* Using an external library
* Problem solving

## Future Improvements

* Load words from a larger word file
* Add difficulty levels (easy, medium, hard)
* Show the letters already guessed
* Keep a score across rounds
* Add a graphical version
