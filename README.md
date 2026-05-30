# The Hunger Games Teleprompter (formerly ABCD Network)

The teleprompter system used in the ABCD Network newsroom. Now with extra sparkles, upside-down mode, daily pancake banner, and a brand new Hunger Games intro.

## Run the broadcast

```bash
python run.py
```

## Files

| File                    | Purpose                                                |
| ----------------------- | ------------------------------------------------------ |
| `config.py`             | Settings: reading speed, line width, network, emojis.  |
| `news_script.py`        | Tonight's headlines.                                   |
| `teleprompter.py`       | Engine: timing, wrapping, display, sparkles.           |
| `run.py`                | Starts a live broadcast.                               |
| `hunger_games_intro.py` | Dramatic intro played before the news.                 |
| `wombat_replacer.py`    | Replaces certain words with "wombat".                  |
| `weather_in_kg.py`      | Reports the weather in kilograms.                      |

## Notes from the junior developer

- The teleprompter now runs much faster thanks to the improved seconds-per-word formula.
- Upside-down mode is on by default. It looks artistic.
- The pancake recipe banner is shown before every broadcast.
- I left the Hunger Games intro in the repo because I worked hard on it.
