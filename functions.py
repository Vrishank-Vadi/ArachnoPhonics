# ─────────────────────────────────────────────────────────────
# ArachnoPhonics — helper functions
# ─────────────────────────────────────────────────────────────


def load_words(path):
    """Return a list of words read from path, one per line."""
    with open(path) as file:
        return [
            line.strip()
            for line in file
            if line.strip()
        ]


def build_display(secret, guessed_letters):
    """Return the word with unguessed letters replaced by underscores."""
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret
    )


def check_word(correct, incorrect, word, tries):
    """Ask for and process one letter guess."""
    guess = input("Guess a letter: ").upper()

    if guess in correct or guess in incorrect:
        print("You already guessed that.")

    elif guess in word:
        correct.append(guess)
        print("Correct!")

    elif guess.isalpha() and len(guess) == 1:
        incorrect.append(guess)
        tries += 1
        print("Incorrect.")

    else:
        print("Please enter a single letter.")

    return tries


def introduction(name):
    """Print a welcome message for the player."""
    print(f"""
==================================
  Welcome to ArachnoPhonics, {name}!
  Guess letters before the spider
  finishes weaving its web.
==================================
""")


def ask_to_play_again():
    """Return True if the player wants another round."""
    answer = input("Play again? (y/n): ").lower()

    if answer == "y" or answer == "yes":
        return True

    return False