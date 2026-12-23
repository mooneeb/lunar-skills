---
name: general-writing-for-agents
description: Write documents that agents read. Use when you write or edit AGENTS.md, CLAUDE.md, or a doc that an agent reaches from them, or when another skill needs these writing rules or terms. For a new or changed skill, tell the user to run `/skill-writing-for-agents`.
license: MIT, see LICENSE. Adapted from writing-for-agents by Matt Pocock.
---

An **agent document** is a file that an agent reads to decide what to do. Examples are `AGENTS.md`, `CLAUDE.md`, a skill, and a doc behind a context pointer. Aim for the same steps on each use, not the same output.

If the document is a skill and `skill-writing-for-agents` did not call this skill, tell the user to run `/skill-writing-for-agents`, and stop. That skill adds the rules that only skills need.

## Steps

1. Read `GLOSSARY.md` in this skill's folder. The rules below use each of its terms with that meaning only.
2. Write or change the document. Follow each section below.
3. Apply each rule in Pruning to each sentence that you wrote or changed.
4. Read `UNSLOP.md` in this skill's folder. Apply each rule to each sentence that you wrote or changed.

**Done when:** each sentence that you wrote or changed obeys each rule in this file and in `UNSLOP.md`.

## Context pointers

The wording of a context pointer decides if the agent reads the material. The quality of the material does not.

- In a line that names a doc, state the condition and the target: "If <condition>, read `<path>`."
- In a skill description, put the leading word or a verb first.
- Write one trigger per branch. Synonyms for one branch are one trigger.
- Leave out what the target already says about itself.
- If the agent misses the material, sharpen the condition first. Move the material into the document only if the agent still misses it.

## Loads

- Keep a line in `AGENTS.md` or `CLAUDE.md` only if most sessions need it. Each line adds context load to every turn. Put the rest in a doc behind a context pointer.
- Leave a document without a context pointer only if the user must decide when to use it, because this adds cognitive load.
- Spend cognitive load where the user's judgment matters, and remove it elsewhere. It is not always bad, because it is the price of the user's control.

## Where material goes

Use the first row that fits.

| If the material is                    | Put it in                                |
| ------------------------------------- | ---------------------------------------- |
| needed by only some branches          | a separate file behind a context pointer |
| an action that the agent does         | a numbered step in the main file         |
| a rule or fact that the agent looks up | a section of the main file              |

**Why:** If the main file keeps too much, material that a use does not need draws attention away from the steps. If you move out too much, you hide material that the agent needs.

- Keep in the main file what every branch needs. Use progressive disclosure for the rest.
- Use co-location for each concept, under one heading.
- If a document has sprawl, move the material of each branch to its own file.

## Completion criteria

A **completion criterion** is the condition that tells the agent that a step is complete.

- End each step, or each group of steps, with a completion criterion that the agent can verify.
- Make the criterion cover all the work, with "each" or "every". "Each changed model is in the report" makes the agent do more than "write a change list".
- If the agent must apply every rule in a document, say so: "apply each rule". A glossary or a router needs no criterion.
- If you see premature completion, sharpen the criterion first. If it cannot be sharper, give the later steps to a sub-agent or a new session. A second file in the same session does not hide the steps after the agent reads it. For the same reason, do not merge 2 sequences that work apart.

**Why:** A vague criterion, such as "the input is understood", lets the agent stop early, because the next step is already in view.

## Leading words

**Why:** The model learned the word in training, so the word recalls a whole idea in a few tokens. Each repeat ties that idea more closely to the task.

- Use one leading word for an idea that the document repeats. Repeat the word itself, never a sentence that explains it.
- Look for an existing term before you coin one, because a coined term needs a definition.
- Replace a description that occurs more than once with a leading word. For example, "fast, deterministic, and low-overhead" becomes "tight".
- Replace a vague condition with a leading word that the agent can verify. For example, "a loop you believe in" becomes "red", because the loop fails on the bug or it does not.
- Use the word that the user, the docs, and the code already use. The agent then connects the request to the document.
- If a leading word is a no-op, use a stronger word. "Thorough" possibly changes nothing where "relentless" does.

## Positive instructions

State the action that you want, because a ban also puts the banned action in the agent's mind. "Do not think of an elephant" makes the reader think of an elephant. For example, write "write one-line comments", not "do not write long comments". Use "Do not" only for a limit that has no positive form. Pair it with the action to take instead, or with the reason.

## Pruning

Prune before you reword, because a reworded sentence that does nothing still costs attention on each use.

Delete the whole sentence if one of these is true:

- **No-op.** The agent acts the same without it. If you are not sure, run the document with and without the sentence.
- **Duplicate.** Another sentence has the same meaning. The repeat makes the point look more important than it is. Keep the one at the step that uses it, so that the document has a single source of truth. A completion criterion that checks a requirement is not a duplicate of the step that states it.
- **Cache.** It restates what one file read or one command shows the agent. Point to the source instead. Keep the copy only if the lookup is expensive, such as a slow command or a search across many files. If 2 sources can conflict, say which one wins.
- **Off topic.** It has no effect on the job of the document.
- **Sediment.** It describes behavior, a file, or a decision that no longer exists.
- **Unlikely case.** It handles a case that the user did not name and that no likely input contains.
- **Enforced.** A script, a type, or a lint enforces it. If one of these can enforce the rule and does not exist, propose it to the user. If the user approves it, build it, and then delete the sentence.

Keep these sentences:

- A requirement from the user, even if the agent is likely to obey it by default. If a script, a type, or a lint enforces it, delete it.
- What the agent cannot find by looking: the unwritten convention, the reason for a choice, and the trap that no file shows.
