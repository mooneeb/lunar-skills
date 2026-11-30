---
name: implement-and-review
description: "Implement one ticket or spec on its own branch, review it with code-review and code-review-ensemble, and open a pull request."
disable-model-invocation: true
metadata:
  source: https://github.com/mattpocock/skills/tree/main/skills/engineering/implement
  owner: Matt Pocock
  repo: https://github.com/mattpocock/skills
---

An **implement-and-review run** is one build of one ticket or one spec on its own branch, from the first test to the pull request. Each status on the pull request comes from a review report or an evidence file of this run, not from your own summary.

## Start

Open a todolist with one entry per phase. If you skip a step, write `skip: <reason>` in its place.

1. Intake
2. Branch
3. Build
4. QA
5. Review
6. Evidence
7. Publish

## Phases

### Intake

1. Find the work. Default: the ticket or spec that the user passed. If the user passed nothing, use the ticket or spec in the conversation. If neither exists, ask the user.
2. Read the work. For a GitHub issue, run `gh issue view <n> --comments`. For a file, read the file.
3. For a GitHub ticket, run `gh api repos/<owner>/<repo>/issues/<n>/parent --jq .number`. If it returns a number, read that issue as the spec. A 404 means that the ticket has no parent.
4. For a GitHub ticket, run `gh api repos/<owner>/<repo>/issues/<n>/dependencies/blocked_by --jq '.[] | select(.state == "open") | .number'`. Each number is an open blocker.
5. If the ticket has a `Blocked by:` line, read it too. `publish.sh` writes that line if a native link fails, and local tickets use it. A blocker in that line is open if its work is not merged into the default branch.
6. If a blocker is open, stop. Tell the user which blocker is open. The outcome is `BLOCKED`.
7. If the status of the ticket is `ready-for-human`, stop. Tell the user, because this ticket needs a person. The outcome is `BLOCKED`.
8. Read each follow-up scenario in the ticket comments. A **follow-up scenario** is a scenario for behavior that the user asks for after the ticket was written. It counts as a scenario of the ticket.
9. If the user asks for behavior that no scenario covers, use the scenario that the user gave. If the user gave none, write one with the next number.
10. Write it in the format of `../create-tickets/TICKET-FORMAT.md`. If that file does not exist, copy the shape of a scenario in the ticket.
11. If the scenario is new, add it to the ticket with the number of the pull request, if one exists. Replace each secret in it with `<redacted>`. For a GitHub ticket, run `gh issue comment <n> --body-file <file>`. For a local ticket, add it to the end of the ticket file. If the work has no ticket, write it in the Reply only.

**Done when:**

- You read the work and each spec that it has.
- No blocker is open, and the status is not `ready-for-human`.
- Each new follow-up scenario is on the ticket.

### Branch

1. Find the default branch. Default: `origin/HEAD`. If `origin/HEAD` is not set, use `main`.
2. Pick the branch from the first row that fits.

   | Condition | Branch |
   | --------- | ------ |
   | The user names the current branch or its pull request, asks to continue the review, or asks to use the current branch. The current branch is not the default branch. | The current branch. |
   | The current checkout is a linked worktree on a non-default branch with no commits past its merge-base. | The current branch. |
   | Each other case. | Create `implement/<ticket-id>-<slug>` from the default branch, in a new worktree at `../<repo>-<slug>`. If the work has no ticket ID, use `implement/<slug>`. If the user asked for the default branch, tell the user that you made a new branch. |

3. Record the merge-base of the branch and the default branch as the base commit.
4. Add `.evidence/` to `$(git rev-parse --git-common-dir)/info/exclude`, because each review snapshot includes each file that git does not ignore.
5. Run each later command in the worktree.

**Done when:** the branch is not the default branch, the base commit is recorded, and the exclude file has `.evidence/`.

### Build

A **seam** is the point where a test drives the code and reads the result, such as the UI, the HTTP API, or one module. The seam that the Testing Decisions section of the spec names is the pre-agreed seam that `tdd` asks for. Do not ask the user to confirm it. If the spec names no seam, ask the user as `tdd` says, and write no test before the user answers. Each other rule in `tdd` applies.

1. Find the typecheck command and the test commands in the repository scripts, the CI config, and the agent docs. If a command does not exist, write `skip: <reason>` for each step that needs it.
2. Call the Skill tool with "tdd". Use its cycles at the seam.
3. If an `automated` scenario has no test, start a cycle with one failing test for it. Name the test after the scenario.
4. If the `Setup:` line of a scenario names a command that does not exist, build the command in this branch.
5. After each `tdd` cycle, run the test file that you changed.
6. Before each commit, run the typecheck command.
7. When the work is done, run the full test suite. Then commit the work to the branch.
8. Report a commit only after `git rev-parse HEAD` shows the new SHA, because a pre-commit hook can still run.

**Done when:** each `automated` scenario has a test with its name, the typecheck and the full test suite pass or have `skip: <reason>`, and the work is committed.

### QA

A **QA run** is one run of the numbered steps under `QA Walkthrough:` of one `automated` scenario or device scenario, in the running product. A **QA round** is one QA run of each of those scenarios. Each QA run has its own QA sub-agent, and the QA sub-agent does each action, because a test can skip the UI.

If the ticket has no scenarios, write `skip: no scenarios` for this phase.

1. If the app is an iOS or Android app and the `device_list` tool is available, read `T3-DEVICES.md`. Without that file, no scenario is a device scenario.
2. Before you build a QA deployment, run `df -h .`. If less than 10 GiB is free, tell the user what uses the space. Do not delete a file without the approval of the user.
3. Before each QA round, build and start the product at the branch head. Record its URL or its device.
4. Do the first QA round. Start 1 QA sub-agent for each QA run, one at a time, because more sub-agents can overload the laptop.
5. Start the next scenario only after the current scenario has `PASS` or `FAIL`.
6. If a QA sub-agent reports `NOT_STARTED` or gives a tool error at its start, start a new QA sub-agent. Do this at most 3 times for each scenario in one QA round.
7. If the scenario still did not start, mark it `FAIL`, and write the reason. Then go to the next scenario.
8. If a scenario fails after it starts, count its fixes in this phase. If the count is below 2, fix the cause and commit the fix. Then restart the product at the new head, and start a new QA sub-agent.
9. If the count is 2, mark the scenario `FAIL`, and go to the next scenario.
10. If the session has no sub-agent tool, do each QA run yourself, one at a time.

For the QA sub-agent brief, paste the text of the template below, and include:

- The full text of the scenario, pasted.
- The URL of the running product, or the `hostId` and the `id` of the device.
- The path of the worktree.
- The base commit.
- In each QA round of the Evidence phase, the absolute path of `EVIDENCE.md`.

<qa-brief-template>

Run the `Setup:` line and each numbered step under `QA Walkthrough:` yourself in the running product. Do not edit the code, commit, or stop the product at that URL. If the `Setup:` line or the first step cannot start, report `NOT_STARTED` and the reason. Otherwise, report `PASS` or `FAIL` for each `Then` and `And` line, and quote what you saw. If the brief gives the path of `EVIDENCE.md`, capture the evidence as that file says, and report the manifest block. Under 400 words.

</qa-brief-template>

If a started QA sub-agent ends with no report, mark the scenario `FAIL`, and write the reason. Then go to the next scenario.

**Done when:** each `automated` scenario and each device scenario passed one QA run in its own QA sub-agent, or has `FAIL` and the reason.

### Review

`code-review` runs 1 time. `scripts/review.sh` of `code-review-ensemble` owns the budget of ensemble rounds. The budget is 3 rounds, or 5 rounds after a critical finding. Each call after a QA fix uses the same budget.

1. Call the Skill tool with "code-review". Give it the base commit as the fixed point, and the spec or tickets.
2. Fix the findings, then commit the fixes. Do not make a fix that adds behavior that the spec, the tickets, or the user do not ask for.
3. Call the Skill tool with "code-review-ensemble".
4. If the first ensemble call of this run shows `round` above 1 or the status `BUDGET_EXHAUSTED`, stop. Tell the user that the branch has an earlier review state. The outcome is `NO_PR`. If the current user message names this branch or its pull request, do not stop. If it asks to continue the review, do not stop.
5. If `code-review-ensemble` stops because `review.sh` exits with code 1, stop. The outcome is `NO_PR`.
6. Fix each `CONFIRMED` finding that is not a `NIT`. The rule on added behavior in step 2 applies.
7. If you made a fix, commit the fixes, and go to step 3.
8. Stop the review if the status is `PASS`, `NO_CHANGES`, `BUDGET_EXHAUSTED`, or `REVIEWER_FAILED`. Also stop if the status is `ISSUES` and step 6 gave no fix.
9. If the status is `NO_CHANGES` and `round` is 0, the branch has no change, and the outcome is `NO_PR`. If `round` is above 0, use the status of the previous report.

**Done when:** step 4, 5, 8, or 9 stopped the review, each fix is committed, and each unfixed finding has a reason.

### Evidence

1. Run the full test suite. If the ticket has scenarios, run each scenario test once more.
2. If the ticket has scenarios, read `EVIDENCE.md`, and do a QA round. Otherwise, write `skip: no scenarios` for this step and for steps 4 to 6.
3. If a QA sub-agent reports `NOT_STARTED`, follow steps 6 and 7 of the QA phase, and make no fix for that scenario. If a test or the QA round shows another failure, count the fixes of that scenario across each repeat. If the count is below 2, fix the cause and commit the fix. Then go to step 3 of the Review phase, and do this phase again.
4. If the count is 2, mark the scenario `FAIL`, and make no more fixes.
5. Stop the product after the last QA round.
6. Write the results table. Give one row to each scenario in `## How to QA` and `## HITL checks`, and each follow-up scenario. The last QA round sets each status. If a cell has no value, write `none`.

<results-template>

| Scenario | Seam | Test | Status |
| -------- | ---- | ---- | ------ |

</results-template>

| Status       | When                                                                                                            |
| ------------ | --------------------------------------------------------------------------------------------------------------- |
| `PASS`       | The evidence of the QA run shows each `Then` and `And` result, and the test passes, if the scenario has a test. |
| `FAIL`       | The test fails, the evidence shows a different result, or you cannot finish the QA run. Add the reason to the cell. |
| `NEEDS_HITL` | The scenario is `HITL`, and you did not run it on a device. Add the device or the tool to the cell.             |

**Done when:**

- Each scenario has a row with a status.
- Each `FAIL` has a reason, and each `NEEDS_HITL` names its device or tool.
- The condition under **Done when:** in `EVIDENCE.md` is true, if the ticket has scenarios.

**Stop:** Do not start the Publish phase before the reviewed tree matches the branch head. The reviewed tree is `.tree` in `state.json`, in the `state_dir` of the last report. The branch head tree is the output of `git rev-parse HEAD^{tree}`. If the status is `BUDGET_EXHAUSTED` or `REVIEWER_FAILED`, start the Publish phase, because its label shows the unfinished review. For another status, if the trees differ, commit each change, and go to step 3 of the Review phase.

### Publish

1. Pick the labels. Use one row from each table.

   | Last ensemble status | Review label              |
   | -------------------- | ------------------------- |
   | `PASS`               | `review:pass`             |
   | `ISSUES`             | `review:issues`           |
   | `BUDGET_EXHAUSTED`   | `review:budget-exhausted` |
   | `REVIEWER_FAILED`    | `review:reviewer-failed`  |

   | First row that fits in the results table | QA label        |
   | ---------------------------------------- | --------------- |
   | A row has `FAIL`.                        | `qa:fail`       |
   | A row has `NEEDS_HITL`.                  | `qa:needs-hitl` |
   | A row has `PASS`.                        | `qa:pass`       |
   | The ticket has no scenarios.             | No label.       |

2. If `open_critical` in the last report is not empty, also add `critical-finding`.
3. Pick the pull request state. If the labels have `review:pass`, no `critical-finding`, and no `qa:fail`, open a ready pull request. Otherwise, open a draft. This rule wins over step 6 of the Triage phase in `code-review-ensemble`, because nobody can merge a draft by accident.
4. Call the Skill tool with "pr". Give it these inputs:
   - The default branch as the base.
   - The ticket number, or no ticket.
   - The results table, each finding that you did not fix, and `open_critical`.
   - The path of `.evidence/manifest.md`, if it exists.
5. If the Skill tool does not list `pr`, do not push the branch. Show the user the results table, and tell the user to open the pull request. The outcome is `NO_PR`.
6. Run each later step from the root of the worktree. Push the branch.
7. If a label does not exist in the repository, create it with `gh label create`.
8. If a pull request for the branch exists, run `gh pr edit`. Remove each other `review:*`, `qa:*`, and `critical-finding` label. Otherwise, run `gh pr create`.
9. Pass the body file that `pr` returns and each label. For a new draft, also pass `--draft`.
10. In the same `gh` command, pass `--attach <file>` for each `screenshot` and `mp4` file in `.evidence/manifest.md`, because `gh` uploads only the attached files.
11. If step 3 picked ready and an existing pull request is a draft, run `gh pr ready`. If step 3 picked a draft and it is ready, run `gh pr ready --undo`.
12. If the pull request existed before this run, run `gh pr comment <n> --body-file <file>` once. The comment has each QA run of this run, with its result and its reason. Replace each secret in it with `<redacted>`.
13. Read the pull request back with `gh pr view`.

**Done when:**

- `gh pr view` shows the picked draft state and each picked label, or the outcome is `NO_PR` and you have the reason.
- The body has each `FAIL` scenario and its reason, in the results table.
- A pull request that existed before this run has one new comment.

**The test:** Does each status and label on the pull request trace to a report or an evidence file of this run at the branch head?

**When it does not apply:**

- The user names more than 1 ticket. Tell the user to run `/implement-and-review` once for each ticket, because each ticket needs its own branch and budget.
- The work is a set of open decisions, not a build. Tell the user to run `/wayfinder`.

**Reply:** If the run stopped before the Publish phase, give the outcome, the reason, and each item below that exists.

- The outcome: `READY_PR`, `DRAFT_PR`, `NO_PR`, or `BLOCKED`.
- The URL of the pull request, its draft state, and its labels from `gh pr view`, or `no PR` and the reason.
- The worktree path, the branch, and the head SHA.
- The last ensemble status, and `round <round> of <limit>`.
- The results table, or `no scenarios`.
- Each `NEEDS_HITL` scenario with its device or tool, because the user runs these next.
- Each new follow-up scenario, with the URL of its ticket comment if it exists.
- Each finding that you did not fix, with its reviewer, its severity, and the reason.
- Each item in `open_critical`, or `none`.
- Each scenario that you could not finish, and the reason, because this shows a defect in the skill, the ticket, or the setup.
- The path of `.evidence/manifest.md`, or `no evidence`.
- The URL of the comment from step 12 of the Publish phase, if it exists.
- Each `skip: <reason>`.
