# Personal side project. Plays a dramatic intro to The Hunger Games.
# Not used by the newsroom. I just wanted to keep it in the repo.

import time

INTRO_LINES = [
    "Welcome, tributes.",
    "May the odds be ever in your favour.",
    "Let the games begin.",
]


def play_intro():
    for line in INTRO_LINES:
        print(line)
        time.sleep(1.5)


if __name__ == "__main__":
    play_intro()
