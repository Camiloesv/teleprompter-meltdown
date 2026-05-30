# ABCD Network Teleprompter

The teleprompter system used in the ABCD Network newsroom. It reads the news script and prints the headlines at a controlled pace so the anchor can follow along on air.

## Run the broadcast

```bash
python run.py
```

## Files

| File              | Purpose                                         |
| ----------------- | ----------------------------------------------- |
| `config.py`       | Settings: reading speed, line width, network.   |
| `news_script.py`  | Tonight's headlines, in reading order.          |
| `teleprompter.py` | Engine: timing, wrapping, on-screen display.    |
| `run.py`          | Starts a live broadcast.                        |

## How a healthy change should look

A good Pull Request **does one thing**. If you want to change the colour scheme, that's one PR. If you want to change the reading speed logic, that's a different PR. Mixing them is how live broadcasts go off the rails.
