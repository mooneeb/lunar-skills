# Drill file format

Save each Drill at `./practice/coding/YYYY-MM-DD-<slug>.md`, where `<slug>` is the LeetCode slug of the problem. The script `scripts/drills.py` reads the frontmatter to compute confidence, difficulty, and the next problem.

## Template

<drill-template>

````markdown
---
date: <YYYY-MM-DD of the start>
start: <HH:MM of the start, with no seconds>
problem: <LeetCode number>
title: <LeetCode title>
url: https://leetcode.com/problems/<slug>/
mode: <pattern | cold | re-solve>
pattern: <pattern id from the status output>
difficulty: <easy | medium | hard>
limit: <limit in minutes>
minutes: <whole minutes taken>
solved: <yes | no>
tests: <passed>/<total>
cause: <Pattern and Cold mode only: Recognition | Approach | Implementation | Edge case | none>
hints: <Re-solve mode only: 0 | 1 | 2 | 3>
---

## Code

```<language>
<the code from the user, unchanged>
```

## First failing case

<The first failing case as the user reported it. If every test passed, write "None.">

## Cause

<Pattern and Cold mode, unsolved only. The reason from the Judgment phase.>

## Note

<Pattern and Cold mode, solved only. The note from the Judgment phase.>

## Hints

<Re-solve mode only. Each hint that you gave, in order, with its rung number.>
````

</drill-template>

## Rules

- **Delete each line and section that does not apply to the mode.**
- **Copy the code from the user unchanged.** A fixed or reformatted copy hides the cause.
