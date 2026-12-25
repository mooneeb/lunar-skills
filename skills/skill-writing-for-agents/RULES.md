# Rules

These rules apply only to skills. `general-writing-for-agents` holds the rules for every agent document, with its `UNSLOP.md`. If they conflict with this file, this file wins.

## Structure

- Use lowercase letters, numbers, and hyphens in the skill name, with at most 64 characters. Use the folder name as the skill name.
- Keep `SKILL.md` at 500 lines or fewer.
- Use `SKILL.md` as the main file. Give each sibling file a context pointer in `SKILL.md`, or in a file that `SKILL.md` points to.
- If a workflow has 2 or more phases, start it with a todolist of the phases. Name each phase with one noun. Use the same noun in the phase heading.
- Write the completion criterion of each phase as `**Done when:**`. Make it cover each step in the phase. In a skill with one phase, end the steps with one `**Done when:**`.
- Put each requirement from the user that no script enforces in the `**Done when:**` of the phase that writes the output. If a requirement keeps an item out of the output, name that item there: "no bullet lacks a PR number". Otherwise, the agent can miss an exception that an earlier step states.
- Find where a hidden error first reaches a write, a post, or a sub-agent. If no person reviews the work before that point, add `**Stop:**`. Put it after `**Done when:**` in the phase before that point. Name the condition that unblocks the next phase.
- End a skill that returns an answer with `**Reply:**`. List the exact contents of the final answer.
- Start the body of a principle, a reference, or a workflow with a bold definition or a thesis. Start a router with its first context pointer. Write no preamble.
- In a reference skill, start with a bold definition: "A **term** is <genus> that <difference>."
- Give the agent a closed set of status words for each state it reports, such as `PASS`, `ISSUES`, and `BLOCKED`.
- Put each block that the agent copies inside a labeled tag. End the tag name with `-template` to complete, `-rules` to obey, or `-example` to copy. An example is `<spec-template>`. The agent copies the nearest example, so make each example correct.

## Description

A description is a context pointer that the agent always sees.

- Write at most 1024 characters.
- For a model-invoked skill, quote the user's literal words in the triggers. A principle also states its rule. It uses `Apply when`, as `skeletons/PRINCIPLE.md` shows.
- For a user-invoked skill, write one line for a human.
- If two skills overlap, name the other skill: "Use `<other-skill>` for <its job>."

## Guardrails

- In a principle, add one yes or no question as `**The test:** <question>`. In a workflow, add it only if the output needs a judgment of quality that `**Done when:**` cannot state. In a principle, if a skip is visible in the output, also add `**You skipped this when:**` and the visible sign.
- In a principle or a workflow, name the failure that the skill prevents. Put it at the step where the failure occurs.
- In a principle, say when the skill does not apply: `**When it does not apply:** <case>`. In a workflow, add this label only if a likely request looks like a fit but is not.
- In a workflow with a todolist, require `skip: <reason>` for each skipped step.
- Put a reason that is longer than one clause under `**Why:**`, in 1 to 3 sentences.
- Give each parameter a default and a fallback.
- If one sub-agent fails, continue with the other sub-agents. Report the failure.

## Composition

- Call a model-invoked skill: `Call the Skill tool with "<name>".` For two skills, write "Call the Skill tool twice", because each call takes one skill.
- Point the user to a user-invoked skill: "tell the user to run `/<name>`". Do not call it with the Skill tool.
- If the output is wrong without a dependency, add a setup line for it. If the output is only worse without a dependency, name the dependency in a sentence.
- If 2 user-invoked skills need the same material, put it in a model-invoked skill that both call, because neither can call the other.
- If there are more user-invoked skills than the user can remember, propose a router. The user then remembers 1 skill, and the router names the others and when to use each.
- Split a skill in 2 only if the user starts each part with a different word, or if another skill must call one part. Each model-invoked skill adds context load.
- List the contents of each sub-agent brief. End the brief with a word limit, such as "Under 400 words." The sub-agent sees nothing else, so paste what it needs. If it can read files, give the path instead.

## Maintenance

- In an existing skill, wait for an observed failure before you change the wording. A review note from the user, or a gap from `**The test:**`, is an observed failure. Name the failure in the commit message.

## Labels

- Use a bold label with a colon only for these fixed labels: `**Done when:**`, `**Stop:**`, `**The test:**`, `**When it does not apply:**`, `**Reply:**`, `**Why:**`, `**Pattern:**`, and `**You skipped this when:**`. A glossary term in bold with a colon is also allowed.

## Terms in these rules

- A yes or no question is "the test".
- A file next to `SKILL.md` is "a sibling file".
