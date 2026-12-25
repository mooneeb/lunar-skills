---
name: skill-writing-for-agents
description: Write a new agentic skill, or change an existing skill after an observed failure.
argument-hint: "Which skill do you want to write or change?"
disable-model-invocation: true
---

A **skill** is a folder of instructions that an agent loads on demand. The description in `SKILL.md` sets when the agent loads it. The body sets what the agent does. Write only sentences that change what the agent does, not an explanation of the task.

Before you start:

1. Call the Skill tool with "general-writing-for-agents". It holds the writing rules and terms that this skill uses. If the Skill tool does not list it, read `SKILL.md` in the `general-writing-for-agents` folder next to this skill's folder. If that folder does not exist, tell the user to install it, and stop.
2. Do only step 1 of that skill now. The phases below cover its other steps.
3. Read `RULES.md` in this skill's folder. It adds the rules that apply only to skills.

## Pick a branch

| The user wants to        | Read        |
| ------------------------ | ----------- |
| write a new skill        | `NEW.md`    |
| change an existing skill | `CHANGE.md` |

The file in that row is the branch file. Read only that file. If no row fits, ask the user which job they want.

The phases of the branch file are step 2 of `general-writing-for-agents`. While you write, follow each section of that skill.

## Start

Open a todolist with one entry per phase. List the phases of the branch file, then Check and Delivery. If the user passed arguments, treat them as the requirements. If you skip a step, write `skip: <reason>` in its place. If you have no todolist tool, write the phases and their status in each reply.

## Shared phases

Run these phases after the phases of the branch file. Apply each rule only to the sentences that you wrote or changed. If a sentence changes after step 1 of Check, do steps 1 and 2 of Check on that sentence before you reply. For that sentence, do the Glossary comparison only on its file.

### Glossary comparison

This is a procedure, not a phase. Check, Delivery, and the branch file say when to do it, and on which files. It covers every sentence in those files, because a sentence that you did not change can also miss a term.

1. Read the `GLOSSARY.md` of `general-writing-for-agents` again, because in the dumb zone you forget its terms.
2. Compare each idea in those files with the terms. If a term fits an idea but the file does not use the term, that is a gap.
3. Show the user each gap: the term, the sentence, and the new sentence. If there is no gap, write `no glossary gaps`.
4. Fix each gap in a sentence that you wrote or changed. Fix a gap in any other sentence only after the user approves it. If the user leaves a gap, do not show it again.

### Check

1. Do steps 3 and 4 of `general-writing-for-agents`, until its `**Done when:**` is true. Skip each rule that conflicts with `RULES.md`.
2. Compare each sentence that you wrote or changed with each rule in `RULES.md`. For each rule that those sentences break, quote the sentence or name the gap. Then fix it, or keep it and write the reason. Then do the Glossary comparison on each file in the file list.
3. If a fix changes what the skill does, show the user the gap and the proposed change. Apply the fix only after the user approves it. A fix that changes only the wording needs no approval.
4. List each requirement from the user. Include each decision from the user that changes what the skill does. For each one, quote the sentence or the script line that carries it, or write `missing`. Add a sentence for each `missing` item, and show the user that sentence. This needs no new approval, because the user already decided it.
5. Show the user the list from step 4. Also show each rule that steps 1 and 2 found broken, with its sentence and its fix or reason. If those steps found none, write `no breaks`. Start the test only after you show both.
6. Choose whether to run the test. Use the first row that fits.

   | If                                                                              | Then                             |
   | ------------------------------------------------------------------------------- | -------------------------------- |
   | you have no sub-agent tool                                                      | write `skip: no sub-agent tool`  |
   | the user asks for the test                                                      | run it                           |
   | the change is only wording                                                      | write `skip: wording only`       |
   | the skill has 2 or more phases, a `**Stop:**`, or a sub-agent                   | run it                           |
   | none of these rows fits                                                         | write `skip: simple skill`       |

7. To run the test, start 2 new sub-agents with the same sample request. Choose a request that reaches the changed sentences. Give each sub-agent the brief in `<trace-brief-template>`.
8. Make sure that each quoted sentence is in the files and settles the guess. If it is not or does not, treat the guess as `none`.
9. Find each gap. In the test, a gap is a difference between the 2 lists of steps, or a `none` guess where another answer changes a step. If a fact that is missing from the sample request settles it, do not count it as a gap. Show the user each missing fact, and add it to the sample request for the next run.
10. Mark the test. Use the first row that fits.

    | If                                 | Mark                             |
    | ---------------------------------- | -------------------------------- |
    | a sub-agent fails                  | `ISSUES`, and report the failure |
    | there is no gap                    | `PASS`                           |
    | the user decided to leave each gap | `ACCEPTED`, and list each gap    |
    | none of these rows fits            | `ISSUES`                         |

11. If the test is `ISSUES`, follow step 3 for each fix. Then run the test again. After you run it 2 times, show the user each remaining gap. If the user approves a fix for a remaining gap, run the test 1 more time. If the user decides to leave a gap, mark the test again with the table in step 10.
12. Show the user the path of each file.

<trace-brief-template>
Read each file at these paths: <path of each file in the file list>. Trace the steps for this request: <sample request>. Run no commands, and change no files. List each step in order. List each guess that you made. For each guess, quote the sentence that settles it, or write `none`. If you write `none`, say if another answer changes a step. Under 400 words.
</trace-brief-template>

**The test:** Does an agent that has only the files in the file list and a sample request take the same steps each time?

**Done when:**

- Each rule that those sentences break has a fix or a written reason.
- Each requirement and each decision in step 4 has a sentence or a script line that carries it.
- The user saw the results in step 5 before the test started.
- The user saw the result of the Glossary comparison for each file in the file list.
- The test has `PASS`, `ACCEPTED` or `ISSUES` with each gap shown to the user, or a `skip:` reason.
- The user has the path of each file.

**Stop:** Do not start the Delivery phase before the user reviews the files. A request to deliver covers only files that did not change after the request. If a file changed, show the user the change and ask again.

### Delivery

1. Do the Glossary comparison on each file in the file list. If you change a file, go back to the **Stop:** of Check.
2. If the user asks, install, commit, or push the skill. Otherwise, leave the files in the target folder.
3. If the branch file gives a commit message, use it.

**Done when:**

- The last Glossary comparison ran after the last change to a file.
- Each file from the file list is in the target folder.
- Each install, commit, or push that the user asked for is complete.

**Reply:**

- The path of each file that you wrote or changed, one per line.
- Each rule that a sentence you wrote or changed still breaks, with its reason.
- The result of the test.
- Each item that the Reply of the branch file adds.
