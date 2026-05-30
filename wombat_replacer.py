# Utility that replaces certain words with "wombat" for fun.
# Currently unused but might be plugged into the teleprompter later.

REPLACEMENTS = {
    "Prime Minister": "wombat",
    "Parliament": "wombat den",
    "Senator": "small wombat",
}


def wombatify(text):
    result = text
    for original, replacement in REPLACEMENTS.items():
        result = result.replace(original, replacement)
    return result


if __name__ == "__main__":
    sample = "The Prime Minister spoke to Parliament today."
    print(wombatify(sample))
