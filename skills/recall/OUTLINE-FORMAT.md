# Outline format

Save the outline as `./recall/<topic>/NNNN-<topic>.html`. The outline is a page of prompts that the user answers from memory, not a page that the user reads.

## Template

The page loads `../../assets/recall.js`. That script adds the confidence marks, the score buttons, the filters, the review log rows, and the export button. Write only the markup below.

<outline-template>

```html
<!doctype html>
<html lang="en" data-recall-id="<topic>/<NNNN>" data-exam-date="<YYYY-MM-DD, or delete this attribute>" data-results="<Follow-up mode only: the results file name, or delete this attribute>">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Recall: <Topic title></title>
  <!-- One <link> for each other .css file in ./assets/, then recall.css. -->
  <link rel="stylesheet" href="../../assets/recall.css">
  <script src="../../assets/recall.js" defer></script>
</head>
<body>
  <header>
    <h1>Recall: <Topic title></h1>
    <p class="recall-sources">Sources: <a href="<path relative to this file, or URL>"><source title></a></p>
    <ol class="recall-instructions">
      <li>Before you open a section, write or say everything that you remember about it in the box.</li>
      <li>Answer each prompt in your head or on paper before you open it. A wrong attempt still helps.</li>
      <li>Choose how sure you are, then open the answer and score yourself.</li>
      <li>On the first day, repeat each prompt until you score it right 3 times.</li>
      <li>A page that feels familiar is not a page that you can recall.</li>
    </ol>
    <nav class="recall-toolbar"></nav>
  </header>

  <section class="recall-log">
    <h2>Review log</h2>
    <p class="recall-schedule"><schedule sentence from the Schedule section></p>
    <table>
      <thead><tr><th>Date</th><th>Section</th><th>Score</th><th>Next review</th></tr></thead>
      <tbody>
        <!-- 8 empty rows for paper use -->
        <tr><td></td><td></td><td></td><td></td></tr>
      </tbody>
    </table>
  </section>

  <section class="recall-section" id="s<n>">
    <h2><Topic name></h2>
    <div class="cold-recall">
      <p>Write everything that you remember about <topic name>. Then compare your list with the prompts below.</p>
      <textarea aria-label="Cold recall for <topic name>"></textarea>
    </div>

    <h3><Subtopic name></h3>
    <div class="prompt" id="p-<n>-<m>" data-kind="<what | why | how | example | contrast>">
      <p class="cue"><Question or cloze sentence></p>
      <details>
        <summary>Show answer</summary>
        <p class="answer"><Answer from the source></p>
        <p class="cite"><a href="<path or URL>"><source title>, <page, section, or timestamp></a></p>
      </details>
    </div>
  </section>

  <!-- Only if 2 or more concepts are easy to confuse. -->
  <section class="recall-section recall-mixed" id="mixed">
    <h2>Mixed review</h2>
    <!-- data-kind="contrast" prompts only -->
  </section>

  <section class="recall-open-questions">
    <h2>Open questions</h2>
    <ul>
      <li><A point that the source does not answer, or "None."></li>
    </ul>
  </section>
</body>
</html>
```

</outline-template>

## Prompt kinds

| `data-kind` | The prompt asks for                                                |
| ----------- | ------------------------------------------------------------------ |
| `what`      | One fact, term, step, or definition. A cloze sentence is a `what`. |
| `why`       | The reason that a fact from the source is true.                    |
| `how`       | The mechanism or the steps of a process.                           |
| `example`   | A concrete example of a concept.                                   |
| `contrast`  | The difference between 2 concepts that are easy to confuse.        |

## Schedule

Write 1 sentence in `.recall-schedule`:

- If there is no exam date, write "Review on day 0, day 1, day 3, day 7, and day 21, then monthly."
- If there is an exam date, divide the number of days from today to the exam by 7. Round to the nearest whole number. The minimum is 1. Write "Exam on <date>. Review every <N> days until the exam."

## Rules

1. **Hide every answer in `<details>`.** Put no answer text, bold terms, or summary next to a cue, because a visible answer turns recall into rereading.
2. **Ask for one fact in each prompt.** Split a list into ordered prompts or overlapping cloze prompts. Do not ask "list all X".
3. **Word each cue so that it points to exactly one answer.** The cue must not hint at the answer.
4. **Ask for a produced answer.** Use short-answer and cloze cues. Do not write multiple-choice or true-or-false cues.
5. **Write the `what` prompts first in each subtopic.** Then add `why` and `how` prompts for the main ideas of the subtopic.
6. **Pair each abstract concept with a definition prompt and an `example` prompt.** If the source gives an example, ask for it. If the source gives none, ask the user for a new example, and write "Any example that <property from the source>" as the answer.
7. **Write `contrast` prompts only for concepts that are easy to confuse.** Put them in the mixed section. If no 2 concepts are easy to confuse, delete the mixed section. Keep all other prompts in the topic order.
8. **Take each answer from the source.** If a prompt needs a fact that the source does not give, delete the prompt and add the point to Open questions. An answer from your own knowledge teaches new material, and that is the job of `/teach`.
9. **Cite a location for each answer.** Use a page, a section heading, a lesson file, or a timestamp.
10. **Order the sections so that the basics come first.** Follow the order of the source, unless a later section defines a term that an earlier section uses.
11. **Use the same plain markup for each prompt.** Do not add inline styles, classes, or emphasis to a cue.
12. **Use the source's terms.** If the source is a `/teach` workspace with a `GLOSSARY.md`, use its terms in cues and answers.

**Why:** these rules apply the research on the testing effect, spacing, and the illusion of fluency. If the user asks why a rule exists, or asks to change a rule, read `EVIDENCE.md`.
