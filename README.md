# Crossy: the crossword agent

An agent that turns a day's news into a 9×9 crossword and learns, from how three player personas do, to get the difficulty right.

The one-page write-up is [writeup.pdf](writeup.pdf). The three final puzzles are `results/final-1.json` to `final-3.json`.

## Run it

Needs Python 3.11 and nothing else. Copy `.env.example` to `.env` and add a World News API key and a Gemini API key.

```
python run.py learn                                     # 5 rounds: play, learn, try the change, keep or undo it
python run.py final 2026-12-20 2026-12-31 2027-01-01    # 3 puzzles from unseen days, and first strategy vs learned
python check_puzzle.py results/final-*.json
```

Puzzles, the improvement log and every version of the strategy are saved in `results/`, with charts in `results/progress.md`. If a run stops, the same command carries on.

News from [World News API](https://worldnewsapi.com).
