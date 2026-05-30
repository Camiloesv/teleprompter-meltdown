# Experimental weather formatter. Reports temperature in kilograms,
# because the junior developer thinks it sounds more scientific.

import random


def forecast():
    weight = random.randint(50, 90)
    return "Tonight's weather forecast is " + str(weight) + " kilograms."


if __name__ == "__main__":
    print(forecast())
