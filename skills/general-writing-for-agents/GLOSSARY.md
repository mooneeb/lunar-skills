# Glossary

The vocabulary for agent documents. Many of the terms come from [writing-for-agents](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents) by Matt Pocock. An entry has an origin only if a source supports it. "See" names a book that explains the idea but is not its origin.

"Pocock's dictionary" is his [dictionary-of-ai-coding](https://github.com/mattpocock/dictionary-of-ai-coding).

## Cost

**Context load**:
The tokens and attention that text costs on each turn because it is always in the context window. An `AGENTS.md` line and a skill description both have it.
_Avoid_: overhead, bloat, token cost

**Cognitive load**:
The cost to the user of remembering which documents exist and when to use each one. It is never a cost to the agent.
_Avoid_: mental overhead, complexity
_Origin_: John Sweller, educational psychology. See Sweller, Ayres, and Kalyuga, _Cognitive Load Theory_. The meaning here is narrower.

**Smart zone**:
The early part of a session, when the context is small and the agent follows instructions and recalls facts well.
_Avoid_: fresh context, context window. The window is the hard limit, and the smart zone ends long before it.
_Origin_: AI coding. Dex Horthy of HumanLayer used it in [a December 2025 post](https://humanlayer.dev/blog/context-efficient-backpressure).

**Dumb zone**:
The later part of a session, when the context is large and the agent forgets instructions and makes more mistakes. The change is gradual. Pocock's dictionary puts the start at 125,000 to 150,000 tokens on frontier models, and says that the number is debated.
_Avoid_: context rot, full context
_Origin_: AI coding. [A November 2025 Turing Post article](https://turingpost.substack.com/p/state-of-ai-coding-context-trust) credits Dex Horthy with the name.

## Structure

**Branch**:
A distinct case that a document handles, so that different uses take different steps. It is not a git branch. Write "git branch" for that.
_Avoid_: path, scenario, mode

**Context pointer**:
A line that names material outside the context and says when to read it. A skill description is one, and so is an `AGENTS.md` line that names a doc.
_Avoid_: reference, link, see also

**Progressive disclosure**:
Keeping in the main file only what each use needs, with the rest behind context pointers.
_Avoid_: lazy loading, splitting
_Origin_: Interface design. See Lidwell, Holden, and Butler, _Universal Principles of Design_.

**Co-location**:
Keeping the definition, the rules, and the exceptions of one concept together, so that the agent reads them together.
_Avoid_: grouping, proximity
_Origin_: Software, for keeping related code together. See Beck, _Tidy First?_.

**Single source of truth**:
The one place that states a meaning, so that one edit changes the behavior everywhere.
_Avoid_: canonical copy, master version
_Origin_: Information systems. See Hunt and Thomas, _The Pragmatic Programmer_.

## Wording

**Leading word**:
A known word or phrase that the document repeats so that the agent recalls a whole idea from it. "Tracer bullet" is one.
_Avoid_: keyword, buzzword, magic word

## Failures

**Premature completion**:
Ending a step before it is complete, because the agent's attention moves to the steps that follow.
_Avoid_: rushing, laziness, early exit

**No-op**:
An instruction that the agent already obeys by default, so that deleting it changes nothing.
_Avoid_: filler, redundant instruction

**Cache**:
Text in a document that copies what the agent can look up, so that it can go out of date. It is not the prompt cache of a model provider.
_Avoid_: copy, mirror, snapshot

**Sediment**:
Old text that stays in a document because adding feels safe and deleting feels risky.
_Avoid_: cruft, legacy text, dead text

**Sprawl**:
The state of a document that is too long, even if each line is useful and unique.
_Avoid_: bloat, verbosity

## Working patterns

**HITL**:
Human in the loop. A person takes part in the end-to-end process, such as to answer a question, make a decision, approve the work, or do a check that an agent cannot do.
_Avoid_: supervised, interactive, manual

**AFK**:
Away from keyboard. The user starts the session and leaves, so the agent must settle each question without the user.
_Avoid_: background agent, autonomous, unattended

## Terms from software and planning

These are ready-made leading words. Use one where its meaning fits.

**Deep module**:
A module with a lot of behavior behind a small interface.
_Avoid_: big module, wrapper
_Origin_: Ousterhout, _A Philosophy of Software Design_.

**Seam**:
A place where you can change behavior without editing the code in that place.
_Avoid_: boundary, hook
_Origin_: Feathers, _Working Effectively with Legacy Code_.

**Code smell**:
A surface sign of a possible deeper design problem. It is a reason to look, not proof of a problem.
_Avoid_: bug, violation, bad code
_Origin_: Kent Beck, in Fowler, _Refactoring_.

**Bounded context**:
The area of a system where each term has one fixed meaning.
_Avoid_: domain, module, service
_Origin_: Evans, _Domain-Driven Design_.

**Vertical slice**:
A piece of work that cuts through every layer that one behavior needs, such as the schema, the API, and the UI. A horizontal slice changes only one layer.
_Avoid_: full-stack ticket, feature slice
_Origin_: Agile story splitting. Bill Wake compared a story to a slice of a multi-layer cake in [an August 2003 post](https://xp123.com/invest-in-good-stories-and-smart-tasks/).

**Tracer bullet**:
A thin, working vertical slice that shows that the parts of the system connect. You keep it, and build on it.
_Avoid_: prototype, spike, first draft, walking skeleton. A walking skeleton has almost no features.
_Origin_: Hunt and Thomas, _The Pragmatic Programmer_.

**Red-green**:
The loop of writing a test that fails, and then writing only enough code to make it pass.
_Avoid_: test-first, test coverage
_Origin_: Beck, _Test-Driven Development: By Example_.

**Design tree**:
The decisions of a design, where each decision branches into the decisions that depend on it.
_Avoid_: question list, roadmap
_Origin_: Design rationale. See Brooks, _The Design of Design_.

**Frontier**:
The items that you can work on now, because nothing that blocks them is still open.
_Avoid_: backlog, next steps
_Origin_: Graph search. See Russell and Norvig, _Artificial Intelligence: A Modern Approach_.

**Fog of war**:
The decisions that you know are coming but cannot state yet, because they depend on open questions.
_Avoid_: unknowns, out of scope
_Origin_: Military writing and strategy games.

**Blast radius**:
The code, the systems, and the users that one change can break.
_Avoid_: impact, scope

**Expand–contract**:
A way to make a breaking change in safe steps: add the new form next to the old form, migrate each caller, and then delete the old form.
_Avoid_: big-bang change, phased migration
_Origin_: Software refactoring, where it is also called parallel change. See [Danilo Sato's article](https://martinfowler.com/bliki/ParallelChange.html).

**Ticket tracker**:
The place where a repo keeps its tickets and specs, such as GitHub Issues, GitLab Issues, Linear, Jira, or local files.
_Avoid_: issue tracker, ticket tool, project board
