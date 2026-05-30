# Teleprompter engine for the ABCD Network newsroom.
#
# Takes a list of news segments and prints them at a controlled
# reading pace so the anchor can follow along on screen.

import time
from config import WORDS_PER_MINUTE, LINE_WIDTH, COUNTDOWN_SECONDS, NETWORK_NAME


def seconds_per_word(wpm):
    # Convert reading speed (words per minute) into seconds per word.
    return 60 / wpm


def wrap_line(text, width):
    # Break a long line into shorter ones that fit the screen width.
    words = text.split(" ")
    lines = []
    current = ""
    for word in words:
        if len(current) + len(word) + 1 <= width:
            if current == "":
                current = word
            else:
                current = current + " " + word
        else:
            lines.append(current)
            current = word
    if current != "":
        lines.append(current)
    return lines


def print_header():
    print("=" * LINE_WIDTH)
    print(NETWORK_NAME + " - LIVE TELEPROMPTER")
    print("=" * LINE_WIDTH)


def countdown(seconds):
    for i in range(seconds, 0, -1):
        print("Starting in " + str(i) + "...")
        time.sleep(1)
    print("ON AIR")
    print()


def display_segment(segment, pace):
    print("[" + segment["title"] + "]")
    lines = wrap_line(segment["text"], LINE_WIDTH)
    for line in lines:
        print(line)
        word_count = len(line.split(" "))
        time.sleep(pace * word_count)
    print()


def run_broadcast(headlines):
    print_header()
    countdown(COUNTDOWN_SECONDS)
    pace = seconds_per_word(WORDS_PER_MINUTE)
    for segment in headlines:
        display_segment(segment, pace)
    print("=" * LINE_WIDTH)
    print("End of broadcast.")
    print("=" * LINE_WIDTH)
