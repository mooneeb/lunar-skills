# Drill format

Save the drill file as `practice/behavioral/YYYY-MM-DD-<slug>.md`. It is the record of one drill, and later attempts at the same question show the progress.

## Template

<drill-template>

```markdown
---
date: <YYYY-MM-DD>
item: <story | tell-me-about-yourself | career-gap | project-walkthrough>
question: <the question as you showed it to the user>
theme: <the theme from QUESTIONS.md>
story: <the story name>
result: <PASS | FAIL> <lines passed>/<lines in the rubric>
time: <M:SS>
pace: <words per minute> wpm <SLOW | OK | FAST>
fillers: <fixed fillers plus the "like" and "so" fillers>
---

# <the question>

## Rubric

| Line | Result | Evidence |
| --- | --- | --- |
| <rubric line> | <PASS | FAIL> | "<the quoted transcript sentences>", <the time taken> of <the limit>, or <what is missing> |

## One change

"<the quoted transcript sentence>" <What to change in it, in 1 or 2 sentences.>

## Transcript

<the transcript as the user pasted it>
```

</drill-template>

## Rules

- **Write `theme` and `story` only for a story.** The other items have no theme and no story.
- **Write one rubric row for each rubric line, in the order of the rubric in `SKILL.md`.** Later attempts at the same question are then easy to compare.
- **Paste the transcript with no changes.** The filler words and the errors stay, because a later count needs the original text.
