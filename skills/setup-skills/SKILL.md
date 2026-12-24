---
name: setup-skills
description: "Set up a repo for the engineering skills: its ticket tracker, its labels, and its domain docs. Run it once per repo, before the other engineering skills."
disable-model-invocation: true
metadata:
  source: https://github.com/mattpocock/skills/tree/main/skills/engineering/setup-matt-pocock-skills
  owner: Matt Pocock
  repo: https://github.com/mattpocock/skills
---

A **setup run** is one session that records where a repo keeps its tickets, its labels, and its domain docs. The engineering skills read those records. A setup run writes the files in `docs/agents/` and one `## Agent skills` block, not code.

## Start

Open a todolist with one entry per phase. If you skip a step, write `skip: <reason>` in its place.

1. Exploration
2. Choices
3. Draft
4. Output

## Phases

### Exploration

1. Run `git remote -v`. Note each remote that points to GitHub or GitLab. A GitLab host can be self-hosted.
2. Look for `.scratch/`. It is a sign that the repo already keeps its tickets as local markdown.
3. Look for `CLAUDE.md` and `AGENTS.md` at the root. If one has an `## Agent skills` block, read the block.
4. If `docs/agents/` exists, read each file in it. An earlier setup run wrote them. `issue-tracker.md` is the old name of `ticket-tracker.md`, so treat it as that file.
5. Look for `GLOSSARY.md` and `GLOSSARY-MAP.md` at the root, `docs/adr/`, and each `src/*/docs/adr/`.
6. Look for `CONTEXT.md` and `CONTEXT-MAP.md`, the old names of the glossary files. If one exists, read it. It is a legacy glossary only if it defines domain terms, because some repos use `CONTEXT.md` for agent instructions.
7. Count the bounded contexts. A **bounded context** is the area of a system where each term has one fixed meaning. Almost every repo has 1.
8. Find out if the `triage` skill is installed. It is installed if your skill list has it, or if a `triage` folder is next to this skill's folder.
9. Show the user what exists and what is missing.

**Done when:** the user sees a finding for each of steps 1 to 8.

### Choices

Ask 1 question at a time, and wait for the answer. Put your recommended answer first, so that the user can accept it in one word.

1. If a legacy glossary exists, offer to rename it to its `GLOSSARY` name. Recommend yes.
2. Ask which ticket tracker to use. A **ticket tracker** is the place where the repo keeps its tickets and specs. Recommend the first row that fits, and offer all 4 trackers.

   | If                         | Recommend      |
   | -------------------------- | -------------- |
   | a remote points to GitHub  | GitHub         |
   | a remote points to GitLab  | GitLab         |
   | neither of these rows fits | Local markdown |

   | Tracker        | Where the tickets are                                            |
   | -------------- | ---------------------------------------------------------------- |
   | GitHub         | The GitHub Issues of the repo, through `gh`                      |
   | GitLab         | The GitLab Issues of the repo, through `glab`                    |
   | Local markdown | Files in `.scratch/<feature>/` in this repo                      |
   | Other          | Another tool, such as Jira or Linear, that the user describes    |

3. If the user picks Other, ask for 1 paragraph that describes how they work with that tracker.
4. If the user picks GitHub or GitLab and no remote points to that host, ask for the repo URL. If the folder is not a git repo, run `git init`. Then run `git remote add origin <url>`.
5. If the user picks GitHub, run `gh repo view`. If the user picks GitLab, run `glab repo view`. If the command does not print the project, tell the user what is missing, then stop.
6. If `triage` is installed, ask: "Do you want to keep the default triage labels?" Recommend yes. The defaults are the labels in `triage-labels.md` in this skill's folder.
7. If the user says no, ask for the names that the tracker already uses for `needs-triage`, `needs-info`, and `wontfix`. Keep `ready-for-agent` and `ready-for-human` as they are, because other skills write those 2 names literally.
8. If the repo has 1 bounded context, use the single-context layout, and do not ask. Otherwise, ask the user to pick a layout.

   | Layout         | Files                                                                         |
   | -------------- | ----------------------------------------------------------------------------- |
   | single-context | `GLOSSARY.md` and `docs/adr/` at the root                                     |
   | multi-context  | `GLOSSARY-MAP.md` at the root, which points to one `GLOSSARY.md` per context  |

9. Pick the instruction file. If `CLAUDE.md` exists, use it. Otherwise, if `AGENTS.md` exists, use it. If neither exists, ask the user which one to create.

**Done when:** each choice has an answer from the user or from a rule in this phase. If the tracker is GitHub or GitLab, step 5 printed the project.

### Draft

1. Draft each file from its template in this skill's folder.

   | File                             | Template                                                              |
   | -------------------------------- | --------------------------------------------------------------------- |
   | `docs/agents/ticket-tracker.md`  | GitHub: `ticket-tracker-github.md`                                    |
   |                                  | GitLab: `ticket-tracker-gitlab.md`                                    |
   |                                  | Local markdown: `ticket-tracker-local.md`                             |
   |                                  | Other: no template. Write it from the paragraph that the user gave.   |
   | `docs/agents/domain.md`          | `domain.md`                                                           |
   | `docs/agents/triage-labels.md`   | `triage-labels.md`, only if `triage` is installed                     |

2. In the GitHub and GitLab drafts, keep the "request surface" flag at `no`. The user can change it in the file later.
3. In the `triage-labels.md` draft, write the names from the Choices phase in the "Label in our tracker" column.
4. Draft the `## Agent skills` block from this template. If `triage` is not installed, delete the `### Triage labels` section. If the tracker is GitLab, end the ticket tracker summary with "Write merge request (MR) descriptions with the `pr` skill."

<agent-skills-template>

```markdown
## Agent skills

### Ticket tracker

<Where the repo keeps its tickets, in 1 line>. See `docs/agents/ticket-tracker.md`.

### Triage labels

<The label names, in 1 line>. See `docs/agents/triage-labels.md`.

### Domain docs

<"Single-context" or "Multi-context">. See `docs/agents/domain.md`.
```

</agent-skills-template>

5. If the tracker is GitHub or GitLab, list the labels of the repo with `gh label list --limit 1000` or `glab label list --per-page 100`. Then list each label below that the repo does not have.
   - `ready-for-agent` and `ready-for-human`
   - `wayfinder:map`, `wayfinder:research`, `wayfinder:prototype`, `wayfinder:grilling`, and `wayfinder:task`
   - If `triage` is installed, each other label in the `triage-labels.md` draft
6. If a file from the table or an `## Agent skills` block already exists, show the user each line that its draft removes. Ask which lines to keep, and put those lines in the draft. If a kept line conflicts with a line in the draft, delete the draft's line. In each kept line, replace the old name of a renamed file with its new name.
7. Show the user each draft, the name of the instruction file, and the list of missing labels. Apply each change that the user asks for.

**Done when:** the user sees each draft, each line that a draft removes, and the list of missing labels. Each requested change is applied, and each line that the user keeps is in its draft.

**Stop:** Do not start the Output phase before the user approves the drafts and the list of missing labels. Each later session follows these files.

### Output

1. If the user accepted a rename in the Choices phase, run `git mv` for each legacy glossary. If `docs/agents/issue-tracker.md` exists, run `git mv` to rename it to `ticket-tracker.md`.
2. Write each approved draft to its path.
3. If the instruction file has an `## Agent skills` block, replace the contents of that block. Otherwise, add the block at the end. Leave each other section as it is, because the user wrote it.
4. Create each missing label with `gh label create "<name>"` or `glab label create --name "<name>"`. If a label fails, continue with the others, and report the error.

**Done when:**

- Each approved draft is at its path, and `docs/agents/issue-tracker.md` does not exist.
- The instruction file has exactly 1 `## Agent skills` block.
- Each label from the approved list is in the repo, or you have its error.

**Reply:**

- The path of each file that you wrote or renamed.
- Each label that you created, and each label that failed with its error, or `no labels`.
- One line: the user can edit the files in `docs/agents/` directly. The user needs to run `/setup-skills` again only to change the tracker or to start over.
