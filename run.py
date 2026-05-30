from teleprompter import run_broadcast
from news_script import HEADLINES
from hunger_games_intro import play_intro
from weather_in_kg import forecast


def warm_up():
    # Mini warm-up routine before going live.
    print("Warming up the studio lights...")
    print("Tuning microphones...")
    print("Loading the pancake batter...")


if __name__ == "__main__":
    warm_up()
    play_intro()
    print(forecast())
    run_broadcast(HEADLINES)
