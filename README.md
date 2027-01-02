# Crossy: a crossword engine that learns

Crossy turns one day's news into a 9×9 crossword, watches three readers try to solve it, and uses what they got wrong to write the next one better. I built it in plain Python with Gemini 3.6 Flash and news from [World News API](https://worldnewsapi.com).

The goal is a puzzle that's hard enough to be interesting: each reader should solve **5 or 6 of the 8 words**.

![A crossword made by the agent, with its clues](docs/puzzle.svg)

The agent made this one from 31 December's news. All three readers solved 6 of 8 on their first play.

<details>
<summary>Show the answers</summary>

**Across:** 1 HARYANA, 4 DEVGN, 5 ALCARAZ, 7 BIRTHDAY, 8 EMAIL
**Down:** 2 ADELAIDE, 3 ZIMBABWE, 6 ARYA

4 Across is a weak clue. All three readers answered VEERU, his first name.

</details>

[How it works](#how-it-works) · [How it learns](#how-it-learns) · [Results](#results) · [Choices](#choices-i-made) · [Limits](#where-the-player-is-unlike-a-real-person) · [Run it](#run-it) · [One-page write-up](writeup.pdf)

## How it works

![Architecture: the news goes to the creator and the player, the learner studies every guess, and the strategy guides the next puzzle](docs/architecture.svg)

**The creator** asks Gemini for more clues than it needs, then filters them. Code throws out any answer it can't find in the article the clue came from. A second Gemini prompt, acting as a strict editor, rejects clues that are vague, unfair or in poor taste. Code then fits 8 connected words into the grid.

**The player** is three readers: a sports fan, an entertainment fan and a current affairs fan. Each reads full articles on their own topic and only headlines for everything else. They write down what they remember *before* seeing any clue, then solve from those notes. They give up after 3, 4 and 6 misses in a row. They never see an answer, never change, and remember nothing from one puzzle to the next.

**The learner** is the only part that changes the creator, and it can only edit one small file, `strategy.json`.

## How it learns

![One learning round: play, diagnose, practise, replay, then keep or undo the change](docs/learning.svg)

The strategy has two parts, and each is learned in the way that suits it.

**The word mix is learned with maths.** Every word has a kind: its topic, plus whether the answer is in a headline or only inside an article. From the guesses, code estimates how often each reader solves each kind of word. Recent puzzles count more, and a kind with few guesses borrows from similar kinds. It then works out the score each reader is likely to get from every allowed mix, including the chance that they give up, and picks the mix that should land closest to 5 or 6. At most 2 words can change kind in a round.

**The clue rules are learned with language.** Gemini sees each clue, what each reader guessed, and which earlier changes helped or didn't. It can add, edit or remove up to 2 rules. Code rejects an edit that doesn't point to real words in the puzzle, or that mentions one of the puzzle's answers, because a rule has to work on any day's news.

**Then the change has to prove itself.** The creator makes a practice puzzle from the same news with the new strategy, and both puzzles are played 3 times. The change is kept only if the practice puzzle is at least 1 word closer to target on average. Otherwise it's undone, and the learner is told it didn't help.

Learning from written feedback comes from [Reflexion](https://arxiv.org/abs/2303.11366) and [GEPA](https://arxiv.org/abs/2507.19457). Keeping a short list of rules and editing it bit by bit comes from [ACE](https://arxiv.org/abs/2510.04618).

### What it learned

| Round | What went wrong | What it tried | Result |
|---|---|---|---|
| 1 | Clues asked about obscure details | Ask about the main event, not side details | **Kept** |
| 2 | Headline clues weren't sharp enough | Use key names from the headline | Undone |
| 3 | Headline clues were too easy | Leave extra names out | Undone |
| 4 | Anyone could guess from the hints | Leave out famous details | **Kept** |
| 5 | Still a little too easy | Use finer details of the story | Undone |

You can see the difference in the clues:

- **Round 1, solved by nobody:** "Spanish university where strength coach Silvia Tuya Vinas previously lectured." (BARCELONA)
- **Round 5, solved by all three:** "High-budget Prime Video spy thriller series cancelled after two seasons" (CITADEL)

The learner also tried other word mixes, but ended on the one it started with. The code writes every diagnosis and decision to the [improvement log](results/improvement_log.md).

## Results

### Five learning rounds

![Words each reader solved in each round](results/solved.svg)

![Words off target in each round](results/off_target.svg)

"Off target" adds up how many words the three readers were away from 5 or 6. It fell from 11 to 2. The puzzles went from far too hard to slightly too easy, and only 2 of the 15 scores landed on 5 or 6.

This chart can't show that learning caused the drop. Every round used different news, and rounds 2 and 3 used the same strategy yet were 7 and 3 off target.

### Did it really improve?

**It learned, but the overall gain is too small to prove.**

Both changes it kept helped when tested on the same day's news, averaged over 3 plays:

| Change kept | Words off target before | After |
|---|---|---|
| Round 1: ask about the main event, plus a new word mix | 9.3 | **5.3** |
| Round 4: leave out famous details, plus a new word mix | 4.7 | **3.0** |

They were kept because they scored better, so part of each gain may be luck. For a fairer test, I had the first creator and the learned creator each make a puzzle from the same three unseen days. Each puzzle was played 3 times.

![First creator against learned creator on the same unseen days](results/comparison.svg)

| | First | Learned |
|---|---|---|
| Plays landing on 5 or 6 | 10 of 27 | **12 of 27** |
| Average words off target (lower is better) | **2.8** | 3.1 |

The learned creator hit the target more often, but missed by more when it missed. It was clearly closer on 31 December and further off on the other two days. The first creator was 11 off in round 1 but far closer here, so much of the earlier gain was probably an easier day.

Luck is also large: the sports fan scored 4, 5 and 0 on the same puzzle. Next I would use more rounds and a steadier player.

## Choices I made

| Choice | Why |
|---|---|
| Keep the strategy in one small file | Any change can be read, tested and undone |
| Maths for the mix, Gemini for the rules | One is counting, the other is language |
| 3 plays and a 1-word margin | One play can be lucky. In my simulation, a simpler test kept about two in three useless changes and this one keeps about one in four. It also misses almost half of the good ones |
| Gemini 3.6 Flash for both agents | Quick and cheap, at about 49 calls a round |

I decided against:

- **Fine-tuning.** Five puzzles are far too little data.
- **Running GEPA or DSPy in full.** They need many more plays than five rounds give.
- **A vector database.** There are at most 8 rules to remember.
- **A creator that rewrites its own code.** It's hard to check and easy to break.

## Where the player is unlike a real person

- It knows too much. In round 5, all three readers solved the same 6 words, whatever their topic.
- Gemini writes the clues and solves them, so a clue that suits it may still confuse a person.
- It solves from tidy notes on every article in its topic. People skim, skip and forget.
- It can't be bored or delighted. A dull answer like SAND costs the creator nothing.

## Run it

You need Python 3.11, with nothing to install. Copy `.env.example` to `.env` and add a World News API key and a Gemini API key.

```
python run.py learn                                     # the 5 learning rounds
python run.py final 2026-12-20 2026-12-31 2027-01-01    # 3 unseen days, first vs learned
python check_puzzle.py results/final-*.json             # dubdub's checker
```

`results/` holds my finished run, so both commands see that the work is done and stop without calling Gemini. **To start a fresh run, rename that folder first.** A round makes about 49 Gemini calls and takes about 6 minutes. If a run stops partway, the same command carries on.

| File | What it does |
|---|---|
| `news.py`, `label.py` | Fetch a day's news, fix its topics and drop repeated stories |
| `creator.py`, `grid.py` | Write and check clues, then fit 8 words into the grid |
| `player.py` | The three readers |
| `learner.py` | Works out what to change |
| `run.py` | Runs the rounds and decides what to keep |
| `charts.py` | Draws the charts |
| `results/` | Puzzles, charts, the improvement log and every version of the strategy |

The three final puzzles are [final-1](results/final-1.json), [final-2](results/final-2.json) and [final-3](results/final-3.json).

I tuned the prompts by hand on 22–25 and 30 December, before the five rounds. The news service's connection failed before round 5, so I restarted the run from its saved state with the same code and strategy.

News from [World News API](https://worldnewsapi.com).
