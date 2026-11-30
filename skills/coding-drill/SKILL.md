---
name: coding-drill
description: Run one timed LeetCode Drill, judge the attempt without hints, and track your confidence in each coding pattern. Use `/behavioral-drill` for behavioral questions.
argument-hint: "Which pattern, or cold, or re-solve with a problem number?"
disable-model-invocation: true
---

A **Drill** is one timed attempt at one LeetCode problem, judged by its tests and a fixed list of causes. The user writes the code, not you.

A path that starts with `./` resolves from the directory where the user ran `/coding-drill`. Other paths resolve from this skill's folder. Run each `scripts/drills.py` command from the directory where the user ran `/coding-drill`, because the script reads `./practice/coding/`.

**When it does not apply:** the user asks for a behavioral question, or for a mock interview with follow-up questions. Tell the user that this skill runs only coding Drills, and write no file.

## Start

Open a todolist with one entry per phase. If you skip a step, write `skip: <reason>` in its place.

1. Intake
2. Pick
3. Attempt
4. Judgment
5. Record

## Phases

### Intake

1. Run `python3 scripts/drills.py status`. The `id` column lists the pattern ids.
2. If the user passed arguments, read them with this table. Default: Cold mode.

   | Argument                                 | Meaning                         |
   | ---------------------------------------- | ------------------------------- |
   | `cold`, or no argument                   | Cold mode                       |
   | `re-solve`                               | Re-solve mode                   |
   | A pattern name, in any wording           | Pattern mode with that pattern  |
   | `easy`, `medium`, or `hard`              | The difficulty                  |
   | A problem number or a LeetCode URL       | The problem                     |

3. In Pattern mode, map the pattern name from the arguments to 1 pattern id. If no id fits, show the user the `pattern` column and ask for one.
4. If the mode is Re-solve, read `RE-SOLVE.md`. Do its steps in place of the Pick and Attempt phases.

**Done when:** you have the mode. In Pattern mode, you also have a pattern id.

### Pick

1. If the user named a problem, go to step 5.
2. Run `python3 scripts/drills.py next --mode <pattern|cold>`. In Pattern mode, add `--pattern <id>`. If the user named a difficulty, add `--difficulty <level>`.
3. Choose a LeetCode problem at the `difficulty` from the output that fits the `pattern`. Do not choose a number in `attempted`, because the user knows a problem that they saw before.
4. Run `python3 scripts/drills.py lookup <slug>`. Accept the problem only if each of these is true:
   - The number, the title, and the difficulty match your choice.
   - `paid_only` is false.
   - The `tags` fit the pattern.

   If you accept the problem, go to the Attempt phase. If you reject the problem, go back to step 3. After 3 rejected problems, ask the user to name a problem, and go to step 5.
5. If the user named a number with no URL and you do not know its slug, ask the user for the URL. Run `python3 scripts/drills.py lookup <slug>`.
6. In Pattern mode, keep the pattern from the arguments. In Cold mode, choose the first id in the `status` output that fits the `tags`. Run `python3 scripts/drills.py next --mode <mode> --pattern <id> --difficulty <difficulty from lookup>`.

If `lookup` prints `{"error": "unreachable"}`, give the user the URL. Ask the user to confirm that the page shows your number, title, and difficulty. Use your knowledge of the problem in place of the `tags`.

In Cold mode, write no pattern name, pattern id, or tag in a message to the user before the Judgment phase. A named pattern turns a Cold Drill into a Pattern Drill.

**Done when:** you have the problem number, the title, the URL, the difficulty, the limit, and the pattern id. The `lookup` output or the user confirms the problem.

### Attempt

1. Run `date "+%Y-%m-%d %H:%M:%S"`. Keep the output as the start.
2. Give the user the problem number, the title, the URL, the difficulty, and the limit in minutes. In Cold mode, tell the user to keep the Topics panel on LeetCode closed.
3. Tell the user to come back with the code, the tests passed out of the total, and the first failing case.
4. If the user asks for a hint before the result, give no hint, because a hint changes what the result measures. Offer to end the attempt now as unsolved. Tell the user that `/coding-drill re-solve` gives hints.
5. If the user ends the attempt with no submission, use `0/0` for the tests.
6. When the user reports, run `date "+%Y-%m-%d %H:%M:%S"`. Subtract the start, and round up to whole minutes. If the user gives the minutes, use them.

**Done when:** you have the start, the code, the tests, the minutes, and the first failing case or `none`.

### Judgment

1. If the attempt is unsolved, choose the cause from this table. If 2 causes fit, choose the higher row, because the earlier gap blocks the later ones.

   | Cause          | Sign                                                                                   |
   | -------------- | -------------------------------------------------------------------------------------- |
   | Recognition    | The code uses no pattern that fits, or a brute force that cannot meet the constraints. |
   | Approach       | The code uses the right pattern, but its steps do not solve the problem.               |
   | Implementation | The steps solve the problem, but the code has a bug.                                   |
   | Edge case      | More than half the tests pass, and the first failing case is an edge input: empty, 1 element, duplicates, negative numbers, or the largest size. |

2. Write the reason for the cause in 1 to 3 sentences. Quote the line of code or the input that shows it. Name the pattern, but give no steps, code, or data structure that solve the problem. The user solves it later in Re-solve mode.
3. If the attempt is solved, use the cause `none`. Write 1 note on what to tighten: the time complexity, the space complexity, or the clarity of the code. Name what to tighten, not how.
4. In Cold mode, tell the user the pattern now.

**Done when:** you have the solved status, the cause, and the reason or the note.

### Record

1. Read `DRILL-FORMAT.md`.
2. Write `./practice/coding/<date>-<slug>.md` from its template. If the file exists, add `-2` to the name, then `-3`.
3. Run `python3 scripts/drills.py check <file>`. If it prints `ISSUES`, fix each issue. Then run it again.
4. Run `python3 scripts/drills.py status`.

**Done when:** `check` prints `PASS` for the file, and you have the new `status` output.

**The test:** Did the user get the problem and the limit, with no hint and no Cold pattern, before they reported the result?

**Reply:**

- The path of the Drill file.
- One result line: `<number> <title> | <mode> | <pattern id> | <difficulty> | solved: <yes|no> | <minutes>/<limit> min | cause: <cause>`. In Re-solve mode, write `hints: <n>` in place of the cause.
- The reason for the cause, or the note.
- The `status` table, unchanged.
- If the `conf` of this pattern is 2 or less, 1 recommendation: `/coding-drill re-solve <number>`, or `/coding-drill <pattern id>`.
