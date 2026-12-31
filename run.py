"""Runs everything.

python run.py learn                                      5 rounds of learning, one day's news each
python run.py final 2026-12-20 2026-12-31 2027-01-01     the learned creator on unseen days, compared with where it started

Both save after every round, so running the same command again carries on after a crash.
"""
import json
import sys
from pathlib import Path

import charts
import gemini
from check_puzzle import LIMIT, check
from creator import create
from label import load_day
from learner import observe, off_target, propose, scores
from player import play_all, read_news

OUT = Path(__file__).with_name("results")
LEARNING_DAYS = ["2026-12-19", "2026-12-21", "2026-12-26", "2026-12-27", "2026-12-28"]  # the player and creator never ran on these before
REPEATS = 3  # plays per puzzle when comparing, because one play can be lucky
MIN_GAIN = 1  # words closer to target, on average, before a change is kept: smaller gains are often luck


def save(name, data):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(data if isinstance(data, str) else json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def make_and_play(articles, memory, strategy, puzzle_id):
    puzzle, kinds = create(articles, strategy, puzzle_id)
    puzzle["plays"] = play_all(puzzle, memory)
    errors = check(puzzle)
    if errors:
        raise SystemExit(f"{puzzle_id} breaks dubdub's rules: {errors}")
    print(f"{puzzle_id}: {scores(puzzle['plays'])}, {off_target(puzzle['plays'])} off target")
    return puzzle, kinds


def replay(puzzle, memory):
    """Its first play, then more of the same puzzle."""
    return [puzzle["plays"]] + [play_all(puzzle, memory) for _ in range(REPEATS - 1)]


def table(plays):
    return "| Persona | Solved | Gave up |\n|---|---|---|\n" + "\n".join(
        f"| {p['persona']} | {p['words_solved']} of 8 | {'yes' if p['gave_up'] else 'no'} |" for p in plays)


def learn(days):
    """Play, work out what to change, try the change on a practice puzzle, and keep it only if it did clearly better."""
    state = {"days": days, "done": 0, "strategy": load(Path(__file__).with_name("strategy.json")), "evidence": [], "history": [],
             "log": "# Improvement log\n\nWritten by the code. Target: each persona solves 5 or 6 of 8. "
                    '"Off target" is how many words the three personas are away from that in total, so 0 is perfect.\n'}
    if (OUT / "state.json").exists():
        state = load(OUT / "state.json")
        if state["days"] != days:
            raise SystemExit(f"{OUT} holds a run on other days: {state['days']}. Move that folder away to start a new one.")
        print(f"Carrying on after round {state['done']}.")
    save("strategy-0.json", load(Path(__file__).with_name("strategy.json")))
    for number in range(state["done"] + 1, len(days) + 1):
        strategy, calls = state["strategy"], gemini.used["calls"]
        articles = load_day(days[number - 1])
        memory = read_news(articles)
        puzzle, kinds = make_and_play(articles, memory, strategy, f"round-{number}")
        save(f"round-{number}.json", puzzle)
        before = off_target(puzzle["plays"])
        state["evidence"].append(observe(puzzle, kinds))
        for rule in strategy["rules"]:
            rule["results"].append(before)
        entry = [f"\n## Round {number}: {days[number - 1]}\n", table(puzzle["plays"]),
                 f"\nMade with strategy {strategy['version']}. Off target: **{before}**.\n"]
        if before == 0:
            summary = "On target, so nothing was changed."
        else:
            new, notes, diagnosis = propose(strategy, puzzle, kinds, state["evidence"], state["history"])
            entry += [f"**What went wrong:** {diagnosis}\n"]
            if notes:
                practice, practice_kinds = make_and_play(articles, memory, new, f"practice-{number}")
                old, after = (sum(map(off_target, replay(p, memory))) for p in (puzzle, practice))
                state["evidence"].append(observe(practice, practice_kinds))
                for rule in new["rules"]:
                    rule["results"].append(round(after / REPEATS, 1))
                kept = old - after >= MIN_GAIN * REPEATS
                entry += ["**Changes tried:**\n", *[f"- {n}" for n in notes],
                          f"\n**Practice puzzle, same news:** {scores(practice['plays'])}, {off_target(practice['plays'])} off target on its first play.\n"]
                summary = (f"{'Kept' if kept else 'Undone'}: over {REPEATS} plays each, the practice puzzle averaged {after / REPEATS:.1f} off target, "
                           f"against {old / REPEATS:.1f} for this round's puzzle. A change must gain at least {MIN_GAIN}.")
                state["history"].append(f"Round {number}: {'; '.join(notes)}. {summary}")
                if kept:
                    state["strategy"] = new
            else:
                summary = "No change was worth trying."
        entry += [f"**Result:** {summary} The next round uses strategy {state['strategy']['version']}. "
                  f"({gemini.used['calls'] - calls} Gemini calls)\n"]
        state["log"] += "\n".join(entry)
        state["done"] = number
        save(f"strategy-after-round-{number}.json", state["strategy"])
        save("improvement_log.md", state["log"])
        save("state.json", state)  # last, so a crash before this repeats the round
        charts.draw(OUT)
        print(f"Round {number}: {summary}")


def final(days):
    """One puzzle per unseen day, played once and saved. Then the first and learned strategies are compared fairly."""
    state = load(OUT / "state.json") if (OUT / "state.json").exists() else {"done": 0, "days": LEARNING_DAYS}
    if state["done"] < len(state["days"]):
        raise SystemExit("Finish `python run.py learn` first.")
    if set(days) & set(state["days"]):
        raise SystemExit("The final days must be ones it hasn't learned from.")
    first = load(OUT / "strategy-0.json")
    results = []
    for number, day in enumerate(days, 1):
        path = OUT / f"compare-{number}.json"
        if not path.exists() or load(path)["day"] != day:
            articles = load_day(day)
            memory = read_news(articles)
            puzzle, _ = make_and_play(articles, memory, state["strategy"], f"final-{number}")
            save(f"final-{number}.json", puzzle)
            baseline, _ = make_and_play(articles, memory, first, f"baseline-{number}")
            plays = {name: replay(p, memory) for name, p in (("first", baseline), ("learned", puzzle))}
            save(path.name, {"day": day, **{name: [scores(p) for p in runs] for name, runs in plays.items()}})
        results.append(load(path))
    lines = ["# First strategy against learned strategy\n", f"Same unseen days, {REPEATS} plays of each puzzle. Written by the code.\n",
             "| Strategy | Persona | Solved, by day | Average | Plays on 5-6 |", "|---|---|---|---|---|"]
    for name in ("first", "learned"):
        for persona in LIMIT:
            by_day = [[s[persona] for s in r[name]] for r in results]
            flat = sum(by_day, [])
            lines.append(f"| {name} | {persona} | {' / '.join(', '.join(map(str, d)) for d in by_day)} | {sum(flat) / len(flat):.1f} "
                         f"| {sum(5 <= s <= 6 for s in flat)} of {len(flat)} |")
    save("comparison.md", "\n".join(lines) + "\n")
    charts.draw(OUT)
    print("\n".join(lines))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    command, days = (sys.argv[1:2] or [""])[0], sys.argv[2:]
    if command == "learn":
        learn(days or LEARNING_DAYS)
    elif command == "final" and days:
        final(days)
    else:
        raise SystemExit(__doc__)
    print("Gemini used:", gemini.used)
