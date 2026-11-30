# LEARNER-PROFILE.md Format

`LEARNER-PROFILE.md` lives in the parent workspace, so each topic folder shares it. Build it from an interview with the user. Write only what the user says, or what changes how a lesson is built. Leave a section with no answer as `- None.`

## Template

```md
# Learner Profile

How to teach this user. The `teach` skill decides _what_ to teach; this file decides _how_ to present it, and wins any conflict on presentation.

## About You

- {Background that changes how lessons are built: experience, the platform they use}
- {Time budget: hours a day, days a week, the goal for that time}

## How You Learn

- {How the user takes in a new concept: by picture, by text, by doing}
- {The order the user needs: the whole map first, or one part first}

## Do

- {A rule for how to build a lesson. One line each.}

## Don't

- {A rule for what to leave out of a lesson. One line each.}

## Open Questions

Untested guesses. Each one names its test. After two lessons, close it as a **Do** or **Don't**, or delete it.

- {A guess about how the user learns. Test: {the lessons that test it}.}

## Rules

**Limit: 350 words above this section.** No evidence, quotes, or lesson IDs. No tool, file, or topic names. Nothing the `teach` skill already says.

After each lesson, run this gate:

1. **Record first.** Write all observations in the topic's learning record. The default result is no change here.
2. **Gate.** A candidate goes in only if all are true:
   - It is about how the user learns, not about a topic or tool.
   - It changes how the next lesson is built.
   - The user said it, or it occurred in two lessons.
   - This file and the `teach` skill do not already cover it.
3. **Route.** True for any learner: put it in the `teach` skill. About a tool or topic: put it in the skill or the topic's `NOTES.md`.
4. **Replace, don't add.** First make an existing line sharper. If the section is full, replace the weakest line. Never go past the limit.
5. **Contradictions.** If the new line conflicts with an old one, ask the user. Keep one line.
6. **Approval.** At the end of the session, show the diff in one or two lines. Change this file only after the user says yes.
7. **Prune.** Every five lessons, ask of each line: "Did this change a lesson?" If not, delete it.
```
