import random
import time
import spiderDraw as sd

from functions import (
    load_words,
    build_display,
    check_word,
    introduction,
    ask_to_play_again
)


SPIDER_STAGES = [
    sd.spider_0,
    sd.spider_1,
    sd.spider_2,
    sd.spider_3,
    sd.spider_4,
    sd.spider_5,
    sd.spider_6
]

MAX_WRONG = 6


def clear_screen():
    """Create space between turns in the browser sandbox."""
    print("\n" * 50)


def apply_result(score, outcome):
    """Update the score after a round."""
    if outcome == "won":
        score += 10
        print("You earned 10 points!")

    elif outcome == "lost":
        score -= 5
        print("You lost 5 points.")

    print("Current score:", score)

    return score


def play_round(words):
    """Play one complete round and return won or lost."""
    secret = random.choice(words).upper()

    correct = []
    incorrect = []
    tries = 0
    game = True

    while game:
        print(SPIDER_STAGES[tries]())
        print()

        progress = build_display(secret, correct)

        print("Word:", progress)
        print("Incorrect guesses:", incorrect)
        print("Wrong guesses:", tries, "out of", MAX_WRONG)
        print()

        tries = check_word(
            correct,
            incorrect,
            secret,
            tries
        )

        progress = build_display(secret, correct)

        if "_" not in progress:
            print()
            print("Word:", progress)
            print("Congrats, you won!")
            game = False
            return "won"

        elif tries >= MAX_WRONG:
            print()
            print(SPIDER_STAGES[MAX_WRONG]())
            print("The spider has devoured you!")
            print("The word was:", secret)
            game = False
            return "lost"

        time.sleep(1)
        clear_screen()


def main():
    """Run the full game and replay loop."""
    name = input("Your name: ")

    introduction(name)

    words = load_words("words.txt")

    if len(words) == 0:
        print("No words were found in words.txt.")
        return

    playing = True
    score = 0

    while playing:
        outcome = play_round(words)

        score = apply_result(score, outcome)

        playing = ask_to_play_again()

        if playing:
            clear_screen()
            print("Starting a new round!")
        else:
            print()
            print("Final score:", score)
            print("Thanks for playing!")


main()