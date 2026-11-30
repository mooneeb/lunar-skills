#!/usr/bin/env python3
"""Read the Drill files of the coding-drill skill and apply its rules.

Commands:
  status   [--dir DIR]                       Table of each pattern: confidence, next difficulty, Drill counts.
  next     [--dir DIR] --mode pattern|cold [--pattern ID] [--difficulty LEVEL] [--seed N]
                                             JSON: the pattern, difficulty, limit, and attempted problems.
  resolve  [--dir DIR]                       JSON: the default Re-solve target, or {"target": null}.
  lookup   SLUG                              JSON: the LeetCode data for the slug, or an error.
  check    FILE...                           PASS, or ISSUES with one line for each problem.

DIR defaults to ./practice/coding.
"""

import argparse
import json
import random
import re
import subprocess
import sys
from pathlib import Path

PATTERNS = [
    ("two-pointers", "Two pointers"),
    ("sliding-window", "Sliding window"),
    ("fast-slow-pointers", "Fast and slow pointers"),
    ("merge-intervals", "Merge intervals"),
    ("tree-bfs-dfs", "Tree BFS and DFS"),
    ("graphs", "Graphs: BFS, DFS, topological sort"),
    ("binary-search", "Binary search"),
    ("top-k-heaps", "Top-K and heaps"),
    ("backtracking", "Backtracking"),
    ("dynamic-programming", "1-D and 2-D dynamic programming"),
    ("hash-maps-prefix-sums", "Hash maps and prefix sums"),
    ("stacks", "Stacks and monotonic stacks"),
]
PATTERN_IDS = [p for p, _ in PATTERNS]
LEVELS = ["easy", "medium", "hard"]
LIMITS = {"easy": 15, "medium": 25, "hard": 40}
FIRST_LEVEL = {"pattern": "easy", "cold": "medium"}
CAUSES = ["Recognition", "Approach", "Implementation", "Edge case", "none"]
MODES = ["pattern", "cold", "re-solve"]
MAX_CONFIDENCE = 5
STEP_UP_RUN = 5
STEP_DOWN_RUN = 2
REQUIRED = ["date", "start", "problem", "title", "url", "mode", "pattern",
            "difficulty", "limit", "minutes", "solved", "tests"]


def parse_frontmatter(path):
    text = Path(path).read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields


def load(directory):
    drills = []
    for path in sorted(Path(directory).glob("*.md")):
        fields = parse_frontmatter(path)
        if fields is None:
            continue
        fields["file"] = str(path)
        drills.append(fields)
    drills.sort(key=lambda d: (d.get("date", ""), d.get("start", ""), d["file"]))
    return drills


def scored(drills, pattern):
    """Pattern and Cold Drills of one pattern, oldest first."""
    return [d for d in drills if d.get("pattern") == pattern and d.get("mode") in ("pattern", "cold")]


def confidence(history):
    value = MAX_CONFIDENCE
    for d in history:
        if d.get("solved") == "yes":
            value = min(MAX_CONFIDENCE, value + 1)
        elif d.get("cause") in ("Recognition", "Approach"):
            value = max(0, value - 1)
    return value


def trailing_run(history, level, test):
    run = 0
    for d in reversed(history):
        if d.get("difficulty") != level or not test(d):
            break
        run += 1
    return run


def next_level(history, mode):
    if not history:
        return FIRST_LEVEL[mode]
    level = history[-1].get("difficulty", FIRST_LEVEL[mode])
    if level not in LEVELS:
        return FIRST_LEVEL[mode]
    index = LEVELS.index(level)
    if trailing_run(history, level, lambda d: d.get("solved") == "yes") >= STEP_UP_RUN:
        return LEVELS[min(index + 1, len(LEVELS) - 1)]
    unsolved_gap = lambda d: d.get("solved") == "no" and d.get("cause") in ("Recognition", "Approach")
    if trailing_run(history, level, unsolved_gap) >= STEP_DOWN_RUN:
        return LEVELS[max(index - 1, 0)]
    return level


def pick_cold_pattern(drills, rng):
    untested = [p for p in PATTERN_IDS
                if not any(d.get("mode") == "cold" and d.get("pattern") == p for d in drills)]
    if untested:
        return rng.choice(untested)
    weights = [MAX_CONFIDENCE + 1 - confidence(scored(drills, p)) for p in PATTERN_IDS]
    return rng.choices(PATTERN_IDS, weights=weights, k=1)[0]


def attempted(drills):
    return sorted({int(d["problem"]) for d in drills if str(d.get("problem", "")).isdigit()})


def cmd_status(args):
    drills = load(args.dir)
    print(f"{'id':<22} {'pattern':<36} {'conf':>4}  {'next (pattern)':<15} {'next (cold)':<12} {'drills':>6} {'cold':>5}")
    for pid, name in PATTERNS:
        history = scored(drills, pid)
        cold = sum(1 for d in history if d.get("mode") == "cold")
        print(f"{pid:<22} {name:<36} {confidence(history):>4}  {next_level(history, 'pattern'):<15} "
              f"{next_level(history, 'cold'):<12} {len(history):>6} {cold:>5}")


def cmd_next(args):
    drills = load(args.dir)
    rng = random.Random(args.seed)
    if args.mode == "cold":
        pattern = args.pattern or pick_cold_pattern(drills, rng)
    else:
        if not args.pattern:
            sys.exit("error: --pattern is required in pattern mode")
        pattern = args.pattern
    if pattern not in PATTERN_IDS:
        sys.exit(f"error: unknown pattern {pattern!r}. Known: {', '.join(PATTERN_IDS)}")
    level = args.difficulty or next_level(scored(drills, pattern), args.mode)
    print(json.dumps({"pattern": pattern, "difficulty": level, "limit": LIMITS[level],
                      "attempted": attempted(drills)}))


def cmd_resolve(args):
    drills = load(args.dir)
    solved_resolves = {d.get("problem") for d in drills
                       if d.get("mode") == "re-solve" and d.get("solved") == "yes"}
    for d in reversed(drills):
        if d.get("mode") in ("pattern", "cold") and d.get("solved") == "no" \
                and d.get("problem") not in solved_resolves:
            keys = ["problem", "title", "url", "pattern", "difficulty", "cause", "file"]
            print(json.dumps({"target": {k: d.get(k) for k in keys}}))
            return
    print(json.dumps({"target": None}))


def cmd_lookup(args):
    query = ("query q($s:String!){question(titleSlug:$s){questionFrontendId title titleSlug "
             "difficulty isPaidOnly topicTags{name}}}")
    body = json.dumps({"query": query, "variables": {"s": args.slug}})
    result = subprocess.run(
        ["curl", "-s", "--max-time", "15", "https://leetcode.com/graphql",
         "-H", "Content-Type: application/json", "-H", "Referer: https://leetcode.com",
         "--data-binary", "@-"],
        input=body, capture_output=True, text=True)
    try:
        question = json.loads(result.stdout)["data"]["question"]
    except (ValueError, KeyError, TypeError):
        print(json.dumps({"error": "unreachable"}))
        return
    if question is None:
        print(json.dumps({"error": "not found"}))
        return
    print(json.dumps({
        "problem": int(question["questionFrontendId"]),
        "title": question["title"],
        "url": f"https://leetcode.com/problems/{question['titleSlug']}/",
        "difficulty": question["difficulty"].lower(),
        "paid_only": question["isPaidOnly"],
        "tags": [t["name"] for t in question["topicTags"]],
    }))


def check_file(path):
    issues = []
    fields = parse_frontmatter(path)
    if fields is None:
        return ["no frontmatter between --- lines at the top"]
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md", Path(path).name):
        issues.append("file name is not YYYY-MM-DD-<slug>.md")
    for key in REQUIRED:
        if not fields.get(key):
            issues.append(f"missing field: {key}")
    mode = fields.get("mode")
    if mode not in MODES:
        issues.append(f"mode {mode!r} is not one of {MODES}")
    if fields.get("pattern") not in PATTERN_IDS:
        issues.append(f"pattern {fields.get('pattern')!r} is not a pattern id")
    level = fields.get("difficulty")
    if level not in LEVELS:
        issues.append(f"difficulty {level!r} is not one of {LEVELS}")
    elif fields.get("limit") != str(LIMITS[level]):
        issues.append(f"limit must be {LIMITS[level]} for {level}")
    if fields.get("date") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fields["date"]):
        issues.append("date is not YYYY-MM-DD")
    if fields.get("date") and not Path(path).name.startswith(fields["date"]):
        issues.append("file name does not start with the date field")
    if fields.get("start") and not re.fullmatch(r"\d{2}:\d{2}", fields["start"]):
        issues.append("start is not HH:MM")
    if fields.get("problem") and not fields["problem"].isdigit():
        issues.append("problem is not a number")
    if fields.get("minutes") and not fields["minutes"].isdigit():
        issues.append("minutes is not a whole number")
    solved = fields.get("solved")
    if solved not in ("yes", "no"):
        issues.append("solved is not yes or no")
    tests = re.fullmatch(r"(\d+)/(\d+)", fields.get("tests", ""))
    if not tests:
        issues.append("tests is not <passed>/<total>")
    if solved == "yes":
        if tests and tests.group(1) != tests.group(2):
            issues.append("solved is yes but not every test passed")
        if fields.get("minutes", "").isdigit() and fields.get("limit", "").isdigit() \
                and int(fields["minutes"]) > int(fields["limit"]):
            issues.append("solved is yes but minutes is over the limit")
    if mode in ("pattern", "cold"):
        cause = fields.get("cause")
        if cause not in CAUSES:
            issues.append(f"cause {cause!r} is not one of {CAUSES}")
        elif (cause == "none") != (solved == "yes"):
            issues.append("cause must be none if and only if solved is yes")
        if "hints" in fields:
            issues.append("hints is only for re-solve")
    if mode == "re-solve":
        if fields.get("hints") not in ("0", "1", "2", "3"):
            issues.append("hints is not 0, 1, 2, or 3")
        elif fields["hints"] == "3" and solved == "yes":
            issues.append("solved must be no after the full solution (hints: 3)")
        if "cause" in fields:
            issues.append("cause is not for re-solve")
    return issues


def cmd_check(args):
    failed = False
    for path in args.files:
        issues = check_file(path)
        if issues:
            failed = True
            print(f"ISSUES {path}")
            for issue in issues:
                print(f"  - {issue}")
        else:
            print(f"PASS {path}")
    sys.exit(1 if failed else 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("status")
    p.add_argument("--dir", default="practice/coding")
    p.set_defaults(func=cmd_status)
    p = sub.add_parser("next")
    p.add_argument("--dir", default="practice/coding")
    p.add_argument("--mode", choices=["pattern", "cold"], required=True)
    p.add_argument("--pattern")
    p.add_argument("--difficulty", choices=LEVELS)
    p.add_argument("--seed", type=int)
    p.set_defaults(func=cmd_next)
    p = sub.add_parser("resolve")
    p.add_argument("--dir", default="practice/coding")
    p.set_defaults(func=cmd_resolve)
    p = sub.add_parser("lookup")
    p.add_argument("slug")
    p.set_defaults(func=cmd_lookup)
    p = sub.add_parser("check")
    p.add_argument("files", nargs="+")
    p.set_defaults(func=cmd_check)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
