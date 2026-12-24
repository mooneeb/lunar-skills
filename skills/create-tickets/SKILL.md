---
name: create-tickets
description: Split a spec into the fewest tracer-bullet tickets that each fit the smart zone of one agent session, and publish them to the ticket tracker of the repo, with blocking links. Use it in place of `to-tickets`, which tends to split work by layer.
argument-hint: "Which spec ticket, URL, or file do you want to split?"
disable-model-invocation: true
metadata:
  source: https://github.com/mattpocock/skills/tree/main/skills/engineering/to-tickets
  owner: Matt Pocock
  repo: https://github.com/mattpocock/skills
---

Each ticket is a **tracer bullet**: a thin vertical slice that makes one user flow work end to end, through every layer that the flow needs. A vertical slice cuts across the layers, not along one layer. After a tracer bullet merges, a person can test its behavior in the product. A ticket that changes one layer, such as "add the table" or "build the API", is a horizontal slice. Nobody can test a horizontal slice until the last ticket merges.

## Start

Open a todolist with one entry per phase. If you skip a step, write `skip: <reason>` in its place.

1. Context
2. Slicing
3. Review
4. Publish

If the user passed arguments, treat them as the spec reference.

## Phases

### Context

1. Find the ticket tracker. A **ticket tracker** is the place where a repo keeps its tickets and specs, such as GitHub Issues, GitLab Issues, Linear, Jira, or local files. Use the first row that fits.

   | If                                                                                                             | Then                                                                                                                  |
   | -------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
   | The user named a tracker, or passed a link to a ticket in one                                                  | Use that tracker for this run                                                                                         |
   | `docs/agents/ticket-tracker.md`, `docs/agents/issue-tracker.md`, `AGENTS.md`, or `CLAUDE.md` names the tracker | Use that tracker                                                                                                      |
   | Each tracker sign points to the same tracker                                                                   | Use that tracker                                                                                                      |
   | None of these rows fits                                                                                        | Recommend that the user runs `/setup-skills` first. Ask which tracker to use if the user wants to continue without it |

   A **tracker sign** is anything in the repo that shows where its tickets are. These are examples, not the full list:

   - Tickets in the GitHub or GitLab project of the remote.
   - Links to Linear or Jira tickets in recent commits, pull requests, or docs.
   - Ticket files in `.scratch/`.

   The host of the code alone is not a tracker sign, because a team can keep its tickets in another tool. A key such as `ENG-123` with no link shows that the team uses a tool such as Linear or Jira, but not which one. In that case, ask the user.

2. Make sure that you can reach the tracker. For GitHub, run `gh auth status`. For local files, skip this step. For another tracker, read one ticket with the CLI or the MCP server that the session has. If this fails, stop. Tell the user what failed, and give the options with your recommendation first, such as the exact command that fixes the access. Do not change to another tracker, unless the user tells you to.
3. Read the spec. If the user passed a ticket, read its title, its body, and its comments. For GitHub, run `gh issue view <number> --json title,body,comments`. If the user passed a path, read the file. If the user passed nothing, use the spec in the conversation. If no spec exists, tell the user to run `/to-spec`, then stop.
4. Read the User Stories and the Testing Decisions sections of the spec. Each ticket quotes its stories, and each `automated` scenario tests at a seam that Testing Decisions names.
5. If `GLOSSARY.md` or `docs/adr/` exists, read them. Use the glossary terms in each ticket.
6. Explore the code that the spec touches. Find the entry points, the layers, and the modules that each user story reaches.
7. List each behavior that the spec leaves undecided, such as a limit with no value. If the list is not empty, ask the user about each item. If an item is about the look or the feel of the product, suggest `/prototype`. Do not guess a behavior in a ticket. An agent builds the ticket **AFK**, with the user away from the keyboard, so nobody is there to stop it from building the wrong thing.

**Done when:** you read the spec and the code that it touches, the user answered each undecided behavior, and you can reach the tracker.

### Slicing

1. Group the user stories by user flow. A **user flow** is a set of stories that share one entry point, the same main data, and one QA demo. A **QA demo** is one sitting in the product where a person sees each behavior of the ticket. Do not group by module or by the Implementation Decisions section of the spec. Each of those groups is a horizontal slice. Write the story numbers of each flow. If a flow covers part of a story, write the part, such as `17 (page turns only)`.
2. Make the first tracer bullet the thinnest version of the main flow that runs through every layer that the feature needs. Put the setup work, such as the schema and the routes, in it. Do not write a ticket for setup work alone, because it has no QA demo.
3. Put each prefactor in the first tracer bullet that needs it. Do not write a separate refactor ticket, because nobody can test it in the product.
4. If the spec has a **wide refactor**, read `WIDE-REFACTOR.md`. A wide refactor is one mechanical change with a blast radius across the whole codebase, such as a rename of a shared column.
5. Apply the size rules to each ticket, so that an agent finishes it in its **smart zone**. The smart zone is the early part of a session, when the agent follows instructions well.

   | Size      | Sign                                                                                  | Action                         |
   | --------- | ------------------------------------------------------------------------------------- | ------------------------------ |
   | Too small | Its QA demo is a step in the demo of another ticket, or it has fewer than 2 scenarios | Merge it into the other ticket |
   | Too big   | It has more than 5 scenarios, 2 or more QA demos, or 2 or more new external services  | Split it by flow               |
   | Medium    | 1 QA demo, 2 to 5 scenarios, and 0 or 1 new external service                          | Keep it                        |

   A **scenario** is one run through the product with one setup, as `TICKET-FORMAT.md` defines it.

6. Count the tickets. If one agent can build the whole spec within the size rules, write 1 ticket. Most specs give 2 to 5 tickets. If the count and the size rules disagree, the size rules win.
7. Add the blocking links. Ticket A is **blocked by** ticket B only if an agent cannot build or test A without code that B writes. For each link, write what A needs from B. If the only reason is that both tickets change the same module, do not add the link. Each agent works on its own git branch. The user or an agent fixes a conflict in the pull request that merges second.
8. Label each ticket. If an agent can build it AFK, with no person there to answer questions, use `ready-for-agent`. If it needs a person, such as to create an API key or to make a design decision, use `ready-for-human`. Put work that needs a person, such as to create an account, in its own `ready-for-human` ticket. That ticket blocks an agent ticket only if the agent cannot test with a fake. A `ready-for-human` ticket with no product behavior does not need the size rules or the test. A ticket with a `HITL` scenario keeps `ready-for-agent`, because a developer runs the `HITL` scenarios after the merge.
9. Write the body of each ticket from `TICKET-FORMAT.md`.
10. Do the test on each ticket. Mark it `VERTICAL` or `REWRITE`. Rewrite or merge each `REWRITE` ticket, then do the test again.

**The test:** After this ticket merges, can a person do its QA demo in the product, with no other unmerged ticket?

**Done when:** every ticket with product behavior is `VERTICAL` and in the Medium row, every blocking link names what the blocked ticket needs, and every story or story part is in one ticket or has `deferred: <reason>`.

### Review

1. Show the user the tracker and the project that gets the tickets, such as `Linear, team ENG`. If the docs of the repo name a different tracker, say so in the same line.
2. Show the user a numbered list of the tickets. For each ticket, show the title, the label, the tickets that block it, and the QA demo in one line.
3. Under the list, show the waves. A **wave** is a set of tickets whose blockers are all in earlier waves. Wave 1 is the **frontier**: the tickets that can start now, because nothing blocks them.
4. Under the waves, show a table with each story or story part and its ticket, or `deferred: <reason>`. A story with no ticket and no reason is a feature that nobody builds.
5. Ask the user which tickets to merge, split, or change. Apply each change. Then do the test and the size rules again on each changed ticket.

**Done when:** the user approves the tracker and the list, and each story or story part has a ticket or `deferred: <reason>`.

**Stop:** Do not start the Publish phase before the user approves the list, because agents start work on each ticket that you post.

### Publish

1. Choose the draft folder. If the tracker is local files, use `.scratch/<feature-slug>/issues/`. If not, run `mktemp -d`.
2. Write each approved ticket to the draft folder from `TICKET-FORMAT.md`. Name each file `<NN>-<slug>.md`, and number the files from `01` in wave order.
3. If the tracker is local files, run `<the folder of this skill>/scripts/publish.sh --check <draft folder>`, and fix each problem that it names. Write the spec to `.scratch/<feature-slug>/spec.md` if it is not a file in the repository. Then skip the other steps.
4. Find the parent ticket. If the spec is a ticket in the tracker, use it. If not, post the spec as a ticket with only the spec content, and use that ticket.
5. Do not edit or close the parent ticket, because the spec belongs to the user. The child tickets of the parent show the progress.
6. If the tracker is GitHub, run `<the folder of this skill>/scripts/publish.sh <draft folder> <parent number> <owner/repo>`. `<owner/repo>` is the repository of the parent issue. The script posts each draft, links it to the parent, and adds each blocking link.
7. If the script exits with code 2, it posted nothing. Fix each problem that it names, then run it again.
8. If the tracker is not GitHub and not local files, read `OTHER-TRACKERS.md`, and do each step in it.

**Done when:** the script printed a row for every draft, every draft is in `.scratch/<feature-slug>/issues/`, or the condition under **Done when:** in `OTHER-TRACKERS.md` is true.

**When it does not apply:** the spec is still in the **fog of war**: it has decisions that nobody can state yet, because they depend on open questions. Tell the user to run `/wayfinder`.

**Reply:**

- The URL of the parent ticket, or the path of the `.scratch/` folder.
- A table of the waves, with the wave, the ID in the tracker, the title, and the label of each ticket.
- The frontier, with the ID and the title of each ticket that can start now.
- Each error from the tracker, such as the `errors` column of a script row, or `none`.
