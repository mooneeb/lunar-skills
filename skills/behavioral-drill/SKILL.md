---
name: behavioral-drill
description: Run one timed behavioral interview drill. Answer a question out loud, paste the transcript and your time, and get a pass or fail for each rubric line.
argument-hint: "Which item or question do you want, if not the next one from the bank?"
disable-model-invocation: true
---

A **behavioral drill** is a practice attempt at one behavioral interview question. The user answers out loud against a timer, and a fixed rubric judges the answer. Judge what the transcript says, not what the user meant.

The path `practice/behavioral/` resolves from the directory where the user ran `/behavioral-drill`. Other paths resolve from this skill's folder. A **drill file** is a file in `practice/behavioral/` that the Record phase writes.

**When it does not apply:** the user wants follow-up questions or a full mock interview. Tell the user that this skill judges one answer with no follow-up questions, and write no file.

## Start

Open a todolist with one entry per phase. If you skip a step, write `skip: <reason>` in its place.

1. Question
2. Judgment
3. Record

## Phases

### Question

1. Find the row in this table that matches the arguments. Text that ends with "?" or starts with "Tell", "Describe", "Give", "What", "How", or "Walk" is a question. Other text is a story name.

   | Arguments                       | Item                     | Question                                                                                               | Slug                                      | Time limit |
   | ------------------------------- | ------------------------ | ------------------------------------------------------------------------------------------------------ | ----------------------------------------- | ---------- |
   | None                            | `story`                  | The bank question with the fewest drill files. Break a tie by bank order.                              | The slug of the question                  | 3:00       |
   | `tell-me-about-yourself`        | `tell-me-about-yourself` | Tell me about yourself.                                                                                | `tell-me-about-yourself`                  | 1:30       |
   | `career-gap`                    | `career-gap`             | Walk me through the gap in your resume.                                                                | `career-gap`                              | 0:30       |
   | `project-walkthrough <project>` | `project-walkthrough`    | Walk me through `<project>`.                                                                           | `project-walkthrough-<project>`           | 2:00       |
   | A question                      | `story`                  | The question as the user wrote it                                                                      | The main words of the question, at most 5 | 3:00       |
   | A story name                    | `story`                  | The bank question that fits the story best. Break a tie by the fewest drill files, then by bank order. | The slug of the question                  | 3:00       |

   The drill files for a slug are the files whose name after the date is the slug, or the slug and `-<number>`. Write each slug in dash-case. Use lowercase, and replace each run of characters that are not letters or digits with 1 hyphen.

2. If the item is `story`, read `QUESTIONS.md`.
3. If the arguments are a story name, find the drill files with that `story:` name, and read their transcripts. If none exists, ask the user for one sentence about the story. Then choose the question.
4. If the question is the user's own, choose the theme in `QUESTIONS.md` that is closest to it.
5. Show the user the question and the time limit. Show nothing else, because the theme and the signal are hints that a real interviewer does not give.
6. Ask the user to answer out loud into a speech-to-text app that keeps filler words, with a timer. Then ask for the transcript and the time taken.
7. If the user pastes a transcript with no time, ask for the time. Do not estimate the time from the word count, because the Time line and the pace then cannot fail.

**Done when:** you have the item, the question, the slug, the time limit, the transcript, and the time taken. For a story, you also have the theme.

### Judgment

1. Write the transcript to a file in a new folder from `mktemp -d`.
2. Run `python3 scripts/count.py <transcript file> <time>`. Write the time as `M:SS`, such as `3:24`.
3. For each "like" and "so" that the script lists, decide if it is a filler. A filler adds no meaning. "It was, like, broken" has a filler, but "it looked like a bug" does not. Add the fillers to the fixed filler count.
4. Judge each line of the rubric for the item as `PASS` or `FAIL`. Quote the 1 or more transcript sentences that each result rests on. For the Time line, give the time taken and the limit, such as `3:40 of 3:00`. If no sentence supports a `PASS`, mark the line `FAIL`, and name what is missing. This step prevents a lenient result that rests on what the user meant.
5. Set the result to `PASS` if every line passes. Otherwise, set it to `FAIL`.
6. Choose the one change that fixes the most `FAIL` lines. If 2 changes fix the same number, choose the change that fixes the first `FAIL` line in rubric order. If every line passes, choose the change that makes the line with the weakest evidence stronger. Quote the sentence to change, and say what to change in it. Do not write a new version of the answer, because the user then repeats your words in place of their own story.
7. If the item is `story`, name the story. Read the transcript of each drill file that has a `story:` name. If one tells the same event, reuse its name. Otherwise, write a new name in dash-case of 2 or 3 words from the main event, such as `payments-migration`.

#### Story rubric

| Line                  | `PASS` when                                                                                                                                   |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Structure             | The answer gives the situation, then the action, then the result, in that order. Judge only the order, because Ownership judges "I" and "we". |
| Ownership             | The answer says what the user did, with "I". An action that the answer gives only with "we" does not count. An opinion, such as "I thought", is not an action. A proposal, a decision, or work that the user did is an action. |
| Specifics             | The answer names concrete details and at least 1 number, such as a date, a size, or a percentage.                                             |
| Result and learning   | The answer states the outcome and what the user learned.                                                                                      |
| Answered the question | The story answers the question that was asked, not a nearby question.                                                                         |
| Signal                | The transcript shows each part of the signal of the theme in `QUESTIONS.md`.                                                                  |
| Time                  | The time taken is at most the time limit.                                                                                                     |

#### Rubric for the other items

Each other item has 4 lines: the item line from this table, then Answered the question, Specifics, and Time from the story rubric.

| Item                     | Item line | `PASS` when                                                                                                       |
| ------------------------ | --------- | ----------------------------------------------------------------------------------------------------------------- |
| `tell-me-about-yourself` | Arc       | The answer covers the present, then the past, then the future. It ends with why the user wants this kind of role. |
| `career-gap`             | Framing   | The answer says what the user did in the gap and ends with what comes next. It contains no apology.               |
| `project-walkthrough`    | Shape     | The answer gives the problem, the design, at least 1 tradeoff, and the result or the current state.               |

**Done when:** each rubric line has `PASS` or `FAIL` and a quote or a missing item. You also have the result, the one change, the pace, and the filler count. For a story, you also have the story name.

**The test:** Does each rubric result rest on a quoted transcript sentence or on a named missing item?

### Record

1. Read `DRILL-FORMAT.md`.
2. Set the file name to `practice/behavioral/YYYY-MM-DD-<slug>.md`, with today's date. If that file exists, add `-2` to the name, or the next free number.
3. If `practice/behavioral/` does not exist, create it.
4. Write the drill file from the template in `DRILL-FORMAT.md`.

**Done when:** the drill file exists and has one rubric row for each rubric line.

**Reply:**

- The result, `PASS` or `FAIL`, with the lines passed out of the lines in the rubric.
- Each rubric line, with `PASS` or `FAIL` and its quote or missing item.
- The one change.
- The time taken, the pace with its flag, and the filler count.
- For a story, the story name.
- The path of the drill file.
