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
_Origin_: John Sweller, educational psychology. See Sweller, Ayres, and Kalyuga, *Cognitive Load Theory*. The meaning here is narrower.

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
_Origin_: Interface design. See Lidwell, Holden, and Butler, *Universal Principles of Design*.

**Co-location**:
Keeping the definition, the rules, and the exceptions of one concept together, so that the agent reads them together.
_Avoid_: grouping, proximity
_Origin_: Software, for keeping related code together. See Beck, *Tidy First?*.

**Single source of truth**:
The one place that states a meaning, so that one edit changes the behavior everywhere.
_Avoid_: canonical copy, master version
_Origin_: Information systems. See Hunt and Thomas, *The Pragmatic Programmer*.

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
Human in the loop. The user is present during the session, and answers, reviews, or redirects as the agent works.
_Avoid_: supervised, interactive, manual

**AFK**:
Away from keyboard. The user starts the session and leaves, so the agent must settle each question without the user.
_Avoid_: background agent, autonomous, unattended

## Terms from software and planning

These are ready-made leading words. Use one where its meaning fits.

**Deep module**:
A module with a lot of behavior behind a small interface.
_Avoid_: big module, wrapper
_Origin_: Ousterhout, *A Philosophy of Software Design*.

**Seam**:
A place where you can change behavior without editing the code in that place.
_Avoid_: boundary, hook
_Origin_: Feathers, *Working Effectively with Legacy Code*.

**Code smell**:
A surface sign of a possible deeper design problem. It is a reason to look, not proof of a problem.
_Avoid_: bug, violation, bad code
_Origin_: Kent Beck, in Fowler, *Refactoring*.

**Bounded context**:
The area of a system where each term has one fixed meaning.
_Avoid_: domain, module, service
_Origin_: Evans, *Domain-Driven Design*.

**Tracer bullet**:
A thin, working slice through every layer of the system, built first to show that the parts connect.
_Avoid_: prototype, spike, first draft
_Origin_: Hunt and Thomas, *The Pragmatic Programmer*.

**Red-green**:
The loop of writing a test that fails, and then writing only enough code to make it pass.
_Avoid_: test-first, test coverage
_Origin_: Beck, *Test-Driven Development: By Example*.

**Design tree**:
The decisions of a design, where each decision branches into the decisions that depend on it.
_Avoid_: question list, roadmap
_Origin_: Design rationale. See Brooks, *The Design of Design*.

**Frontier**:
The items that you can work on now, because nothing that blocks them is still open.
_Avoid_: backlog, next steps
_Origin_: Graph search. See Russell and Norvig, *Artificial Intelligence: A Modern Approach*.

**Fog of war**:
The decisions that you know are coming but cannot state yet, because they depend on open questions.
_Avoid_: unknowns, out of scope
_Origin_: Military writing and strategy games.
