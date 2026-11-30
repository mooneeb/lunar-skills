---
name: recall
description: Turn source material that you already study into an HTML recall outline for revision. Use `/teach` to learn a topic that you have not studied.
argument-hint: "Which sources do you want to revise, and is there an exam date?"
disable-model-invocation: true
---

A **recall outline** is an HTML page of prompts with hidden answers, taken from source material that the user already studies. It tests the user on the source, not on new material.

A path that starts with `./` resolves from the directory where the user ran `/recall`. Other paths resolve from this skill's folder.

**When it does not apply:** the user asks to learn a topic, not to revise one. Tell the user to run `/teach`, and write no files.

## Start

Open a todolist with one entry per phase. If you skip a step, write `skip: <reason>` in its place.

1. Intake
2. Draft
3. Check
4. Delivery

## Phases

### Intake

1. If the user passed arguments, treat each path, URL, or block of text as a source. Treat a date as the exam date, and ignore the word "exam" next to it. Treat other words as the topic.
2. Choose the topic. Default: the topic that the user names. If the user names none, use the title in `MISSION.md` of a `/teach` workspace source. Otherwise, use the title of the first source. Convert the topic to dash-case. Write it in lowercase, and replace each run of characters that are not letters or digits with 1 hyphen. An example is `Statistics for A/B testing`, which becomes `statistics-for-a-b-testing`.
3. Find the pending results files. A pending results file is a `./recall/<topic>/*.results.json` file that no outline in that folder names in its `data-results` attribute. If the user names no topic and passes no sources, search every `./recall/*/` folder.
4. Choose the mode from this table.

   | Sources passed | Pending results file | Mode                                    |
   | -------------- | -------------------- | --------------------------------------- |
   | Yes            | No                   | New                                     |
   | No             | Yes                  | Follow-up                               |
   | Yes            | Yes                  | Ask the user: New or Follow-up          |
   | No             | No                   | Ask the user for sources, then use New  |

5. If the mode is Follow-up, read `FOLLOW-UP.md`. Do the Intake steps in that file in place of steps 6 to 8.
6. Read each source in full.

   | Source               | Action                                                                                                     |
   | -------------------- | ---------------------------------------------------------------------------------------------------------- |
   | File path            | Read the file.                                                                                             |
   | URL                  | Fetch the page. If the fetch fails, ask the user to paste the text.                                        |
   | Pasted text          | Use the text. Its location is "pasted text" with the nearest heading.                                      |
   | `/teach` workspace, which is a folder with a `MISSION.md` file or a `lessons/` folder | Read the lessons that the user names. Default: every file in the `lessons/` folder of the workspace. Also read `MISSION.md` and `GLOSSARY.md` of the workspace if they exist. Only the lesson files are sources. |

   Write no file in a `/teach` workspace, because `/teach` and `recall` keep separate records.
7. Set the exam date. Default: none.
8. Search `./recall/<topic>/*.html` for the path or URL of each source file. Before you compare paths, make each path absolute. Resolve a path in an outline from the folder of that outline. If an outline lists one of the same source files, show the user its path. Ask the user to choose: replace that outline, or write a new one.

**Done when:** you have the mode, the topic, the exam date or "none", and the full text of each source. If an outline lists the same source, the user has chosen to replace it or to write a new one.

### Draft

1. Read `OUTLINE-FORMAT.md`.
2. Copy `assets/recall.css` and `assets/recall.js` into `./assets/` if they are not there. Do not overwrite a file that is already in `./assets/`, because other outlines and `/teach` lessons use it.
3. Choose the number. If the user chose to replace an outline, use its number. Otherwise, use the highest `NNNN` in `./recall/<topic>/` plus 1. Default: `0001`.
4. Write `./recall/<topic>/NNNN-<topic>.html` from the template and the rules in `OUTLINE-FORMAT.md`.

**Done when:** the outline file exists, and each prompt in it has an answer and a cited location from a source.

### Check

1. Start a new sub-agent with the checker brief. Do not run `scripts/check-outline.py` yourself, because a checker that shares your context also shares your guesses about the source.
2. If the checker reports `ISSUES`, fix each issue in the outline. Then start a new sub-agent with the same brief.
3. Stop after 2 checker runs. Keep each remaining issue for the Reply.
4. If a sub-agent fails, treat the result as `ISSUES`, and report the failure.

For the checker brief, include:

- The absolute path of the outline.
- The absolute path of `scripts/check-outline.py`.
- In Follow-up mode, the absolute path of the results file.
- The absolute path or URL of each source. Paste each pasted-text source in full.

<checker-brief-template>
Run `python3 <script path> <outline path>`. In Follow-up mode, add `--results <results path>`. Then read the outline and each source. For each prompt, make sure of these 3 points:

1. The source says what the answer says, at the location in the `.cite` element.
2. The cue does not hint at the answer.
3. The cue asks for one fact.

Change no files. If the script prints `PASS` and you find no problem, report `PASS`. Otherwise, report `ISSUES`, then one line for each problem with the prompt id and the problem. For each problem with point 1, quote the source text. Under 400 words.
</checker-brief-template>

**Done when:** the last checker reports `PASS`, or 2 checker runs are complete and you have each remaining issue.

**The test:** Does the source say what each answer in the outline says, at the cited location?

### Delivery

1. Run `open ./recall/<topic>/NNNN-<topic>.html`. If the command fails, give the user the path.

**Done when:** the outline is open, or the user has its path.

**Reply:**

- The path of the outline.
- The mode: `New` or `Follow-up`.
- The number of prompts and the number of open questions.
- The check status, `PASS` or `ISSUES`, with each remaining issue.
- This sentence: "After a review, click Export results, put the file in `./recall/<topic>/`, and run `/recall` to get a follow-up outline for your weak prompts."
