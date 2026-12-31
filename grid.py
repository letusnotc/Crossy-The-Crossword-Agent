"""Picks 8 answers from a pool and fits them into a connected 9x9 crossword.

Most fixed sets of 8 can't fit a 9x9 grid at all, so offer more answers than you need.
"""
import random
import re

SIZE, WORDS = 9, 8
STEP = {"across": (0, 1), "down": (1, 0)}


def _crossings(cells, word, r, c, d):
    """How many placed letters the word would cross here, or 0 if it can't go here."""
    dr, dc = STEP[d]
    end = len(word)
    if (r - dr, c - dc) in cells or (r + dr * end, c + dc * end) in cells:
        return 0
    rows = [y for y, _ in cells] + [r, r + dr * (end - 1)]
    cols = [x for _, x in cells] + [c, c + dc * (end - 1)]
    if max(rows) - min(rows) >= SIZE or max(cols) - min(cols) >= SIZE:
        return 0
    crossed = 0
    for i, letter in enumerate(word):
        y, x = r + dr * i, c + dc * i
        if (y, x) in cells:
            there, directions = cells[y, x]
            if there != letter or d in directions:
                return 0
            crossed += 1
        elif (y + dc, x + dr) in cells or (y - dc, x - dr) in cells:
            return 0  # side by side with another word, which would spell nonsense
    return crossed


def _attempt(pool, need, rng):
    """Place words one by one, preferring more crossings. Coordinates may go negative; build() shifts them."""
    waiting = sorted(pool, key=lambda w: len(w) + rng.uniform(0, 8), reverse=True)
    cells, placed, need = {}, [], dict(need)
    while any(need.values()):
        for word in waiting:
            if not need.get(pool[word]):
                continue
            if cells:
                spots = {(y - STEP[d][0] * i, x - STEP[d][1] * i, d)
                         for (y, x), (letter, used) in cells.items() for d in STEP if d not in used
                         for i, w in enumerate(word) if w == letter}
                options = [(_crossings(cells, word, *s) + rng.random(), s) for s in sorted(spots)]
                options = [o for o in options if o[0] >= 1]
            else:
                options = [(1, (0, 0, rng.choice(list(STEP))))]
            if options:
                break
        else:
            return None
        r, c, d = max(options)[1]
        for i, letter in enumerate(word):
            cell = (r + STEP[d][0] * i, c + STEP[d][1] * i)
            cells[cell] = (letter, cells.get(cell, ("", ""))[1] + d)
        placed.append((r, c, d, word))
        waiting.remove(word)
        need[pool[word]] -= 1
    return cells, placed


def build(pool, need, seed=0, tries=200):
    """The layout with the most crossings as {"grid", "words"}, or None if nothing fits.

    pool maps each answer to its kind; need says how many answers of each kind to use, 8 in total.
    """
    bad = [a for a in pool if not re.fullmatch(f"[A-Z]{{3,{SIZE}}}", a)]
    if bad or sum(need.values()) != WORDS:
        raise ValueError(f"need must add up to {WORDS} ({need}) and answers must be 3-{SIZE} letters A-Z (bad: {bad})")
    rng = random.Random(seed)
    layouts = [found for found in (_attempt(pool, need, rng) for _ in range(tries)) if found]
    if not layouts:
        return None
    cells, placed = min(layouts, key=lambda layout: len(layout[0]) - sum(len(p[3]) for p in layout[1]))  # most shared letters
    top, left = min(y for y, _ in cells), min(x for _, x in cells)
    grid = ["".join(cells.get((top + r, left + c), "#")[0] for c in range(SIZE)) for r in range(SIZE)]
    number = {start: n for n, start in enumerate(sorted({(r, c) for r, c, _, _ in placed}), 1)}
    return {"grid": grid, "words": [
        {"id": f"{number[r, c]}{d[0].upper()}", "direction": d, "row": r - top + 1, "col": c - left + 1, "answer": word}
        for r, c, d, word in sorted(placed)]}
