# Follow-up mode

A **follow-up outline** is a recall outline that tests only the weak prompts from a results file. A weak prompt has `"weak": true` in the results file.

## Intake

1. If 2 or more results files are pending, ask the user to choose one.
2. Read the results file. If no prompt in it is weak, tell the user that the file has no weak prompts and that they can delete it. Then stop, and write no outline.
3. Read the outline that the `outline` field names. It is in the same folder as the results file.
4. Read each source that the `.recall-sources` element of that outline lists. If a source is a URL and the fetch fails, ask the user to paste the text.
5. Take the exam date from the `data-exam-date` attribute of that outline. Default: none.

## Draft

Use the template and the rules in `OUTLINE-FORMAT.md`, with these changes:

1. Set `data-results` on `<html>` to the file name of the results file.
2. Order the weak prompts. Put each prompt with `"confidentError": true` first, then each prompt whose last score is `wrong`, then each prompt whose last score is `partly`.
3. Make one `recall-section` for each section of the original outline that has a weak prompt. Keep the cold-recall box in each section.
4. For each weak prompt, write 3 or more prompts with `data-follows="<weak prompt id>"`:
   1. The original cue and answer, with no change.
   2. A `why` or `how` prompt about the same fact.
   3. A `contrast` prompt if the source names a concept that is easy to confuse with the fact. Otherwise, an `example` prompt.
5. Put the `contrast` prompts next to the prompts that they follow, not in a mixed section. Write no mixed section.

**Why:** the user can memorize the wording of one cue without the fact. Prompts from other angles test the fact.
