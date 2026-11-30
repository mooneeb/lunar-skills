#!/usr/bin/env python3
"""Count the words, the pace, and the filler words in a transcript.

Usage: count.py TRANSCRIPT_FILE TIME

TIME is M:SS, such as 3:24, or a number of seconds, such as 204.

Prints the word count, the time, the pace in words per minute with a flag
(SLOW below 120, OK from 120 to 170, FAST above 170), the fixed filler count,
and each "like" and "so" with the words around it. The agent decides which
"like" and "so" occurrences are fillers.
Exit code: 0 on success, 2 if the file cannot be read or TIME is malformed.
"""
import re
import sys

SLOW = 120
FAST = 170
CONTEXT = 4

WORD = re.compile(r"\d+(?:[.,]\d+)*%?|[A-Za-z0-9]+(?:['’][A-Za-z]+)*")
SINGLE_FILLERS = [
    ("um", re.compile(r"u+m+")),
    ("uh", re.compile(r"u+h+")),
    ("er", re.compile(r"e+r+m*")),
    ("ah", re.compile(r"a+h+")),
    ("hmm", re.compile(r"h+m+")),
    ("basically", re.compile(r"basically")),
]
PHRASE_FILLERS = [("you know", ("you", "know")), ("i mean", ("i", "mean"))]
AMBIGUOUS = {"like", "so"}


def parse_time(text):
    text = text.strip()
    match = re.fullmatch(r"(\d+):([0-5]\d)", text)
    if match:
        seconds = int(match.group(1)) * 60 + int(match.group(2))
    elif re.fullmatch(r"\d+", text):
        seconds = int(text)
    else:
        return None
    return seconds if seconds > 0 else None


def main(argv):
    if len(argv) != 3:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    seconds = parse_time(argv[2])
    if seconds is None:
        print(f"error: TIME must be M:SS or seconds, got {argv[2]!r}", file=sys.stderr)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as handle:
            text = handle.read()
    except OSError as error:
        print(f"error: cannot read {argv[1]}: {error}", file=sys.stderr)
        return 2

    words = WORD.findall(text)
    lower = [w.lower().replace("’", "'") for w in words]

    counts = {}
    for name, pattern in SINGLE_FILLERS:
        n = sum(1 for w in lower if pattern.fullmatch(w))
        if n:
            counts[name] = n
    for name, (first, second) in PHRASE_FILLERS:
        n = sum(1 for a, b in zip(lower, lower[1:]) if a == first and b == second)
        if n:
            counts[name] = n

    pace = round(len(words) / (seconds / 60))
    flag = "SLOW" if pace < SLOW else "FAST" if pace > FAST else "OK"

    print(f"words: {len(words)}")
    print(f"time: {seconds // 60}:{seconds % 60:02d}")
    print(f"pace: {pace} wpm {flag}")
    detail = ", ".join(f"{name} {n}" for name, n in counts.items())
    print(f"fixed fillers: {sum(counts.values())}" + (f" ({detail})" if detail else ""))

    hits = [i for i, w in enumerate(lower) if w in AMBIGUOUS]
    print(f"like and so: {len(hits)}")
    for number, i in enumerate(hits, 1):
        start = max(0, i - CONTEXT)
        before = " ".join(words[start:i])
        after = " ".join(words[i + 1 : i + 1 + CONTEXT])
        print(f"  {number}. {lower[i]}: ...{before} [{words[i]}] {after}...")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
