---
source: https://github.com/cursor/plugins
path: pstack/skills/unslop/SKILL.md
commit: df58112
author: Lauren Tan
license: MIT, see UNSLOP-LICENSE
changes: The body is adapted from upstream. It adds rules drawn from ASD-STE100 Issue 9, and keeps only the rules that change how an agent reads a document, plus a few style rules.
---

# Unslop

This file holds every rule for the English of an agent document. Most rules remove a second reading, a vague instruction, or words that carry no instruction. The Format rules keep all documents in one style. The rules draw on **ASD-STE100 Simplified Technical English**, but a document does not have to conform to it.

Scan the text for each pattern below, and rewrite each match. Keep the meaning. If a word-for-word replacement is not enough, change the construction of the sentence.

A quoted bad example in this file shows the bad form. Do not copy it.

## One reading

- **Ambiguous modal verbs.** The agent cannot tell a permission from a possibility, or a rule from a suggestion. Replace each word in this table.

| Do not write     | Write                                                |
| ---------------- | ---------------------------------------------------- |
| "may"            | "can" for a permission, or "possibly"                |
| "might", "could" | "can" or "possibly"                                  |
| "should"         | "must" for a true invariant, or "if" for a condition |

- **Synonym cycling.** Give each concept one name, and repeat that name exactly. "Draft", "proposal", and "candidate" in one document read as 3 different things.
- **One meaning per word.** Use each word with one meaning only, and as one part of speech only. If "check" names a phase, do not also use it as a verb for "inspect".
- **Defined terms.** Define each new term at its first use.
- **Real identifiers.** Use the real identifier: the command, the path, the key, or the flag.
- **Numbers.** Use numbers, not adjectives: "2 to 4 questions", not "a few questions".
- **Noun clusters.** Do not stack more than 3 nouns: "the error report", not "the skill folder build error report".
- **Active voice.** Name the actor. "The draft is approved" hides who approves it. Write "the user approves the draft".
- **Over-compression.** Dropped articles, fragments, arrows, and abbreviations make the reader decode the text. "Parser rejects bad date → exit 2, no write" becomes "The parser rejects a bad date, exits with code 2, and writes nothing."

## Clear instructions

- **Imperative for steps.** Use the imperative for instructions and the present tense for facts.
- **One instruction per sentence.** If 2 actions occur at the same time, write them in one sentence.
- **Condition first.** Write the condition, then the command: "If X, do Y."
- **Concrete verbs.** Use a verb that names an action you can see: pin, trace, write, run, delete.
- **Reasons.** Give a reason in one "because" clause where the agent can misapply a step.
- **Dense sentences.** If the reader has to reread a sentence, split it. Write at most 20 words in an instruction and at most 25 words in a description.
- **Lists and tables.** Use a numbered list for steps and a table for choices.
- **The agent and the user.** Address the agent as "you". Call the human "the user".

## No empty words

- **Say what it does, not how it feels.** "The database stays close at hand" names a feeling. "`.toSQL()` returns the exact string sent to the database" names the mechanism. If you cannot restate a sentence as an instruction, a fact, or a number, cut it.
- **Metaphor and flourish.** Use the literal phrase: "base", not "substrate", and "a parameter worth varying", not "a dial worth turning". An established term from a known field is allowed, such as _tracer bullet_ or _red-green-refactor_.
- **AI vocabulary.** Replace words such as crucial, delve, enhance, foster, intricate, leverage, pivotal, robust, seamless, showcase, underscore, and utilize with a plain word.
- **Superficial -ing phrases.** Delete endings such as "ensuring quality" and "highlighting the need for care".
- **Fancy ways to say "is".** Replace "serves as", "stands as", and "boasts" with "is" or "has".
- **"Not just X, but Y."** State the point.
- **Rule of three.** Use the natural number of items.
- **Vague attributions.** Name the source, or delete the claim. A sign is "experts believe".
- **Filler and hedging.** "In order to" becomes "To". Delete "It is important to note that". "Could potentially" becomes "can".
- **Weak adverbs.** Replace "significantly improves" with the measured change, or delete the adverb.

## Format

- **Boldface.** Use bold for a term at its definition, a fixed label, or a lead-in that names the item.
- **Em dashes.** Write 2 sentences, because an em dash hides how the 2 parts relate.
- **Headings.** Use sentence case.
- **Emojis.** Remove decorative emojis.
- **Contractions.** Write "does not", not "doesn't".
- **Semicolons.** Write 2 sentences.
- **Parentheses.** In prose, write the aside as a sentence, or delete it.
- **Spelling.** Use American spelling: "organize", not "organise".
