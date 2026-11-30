# Evidence

**Evidence** is a screenshot, an MP4 video, or a text file of command output that shows one result of a scenario in the running product. Each piece has a caption with the expected result and the actual result. Capture it in each QA round of the Evidence phase. A fix starts a new QA round, so the last round shows the head SHA of the pull request.

## Pick the recorder

1. If the session has device tools or browser tools that record, use them. Follow the numbered steps under `QA Walkthrough:` of the scenario.
2. Otherwise, if the test of the scenario drives the UI and its tool can record, such as Playwright video, use it.
3. Otherwise, if a command or an API call shows the result, write both to a text file.
4. Otherwise, write `no evidence: <reason>` in the manifest block of the scenario. Report the scenario as `FAIL`, because a scenario with no evidence is not finished.

A `HITL` scenario that you did not run on a device gets no evidence. Its row in the results table is `NEEDS_HITL`.

## Pick the kind

For each `Then` and `And` line, ask: can one frame show this result?

| Kind         | Use when                                                                   | Example                                                  |
| ------------ | -------------------------------------------------------------------------- | -------------------------------------------------------- |
| `screenshot` | One frame shows the result.                                                | The list shows `qa@example.com` with the status Pending. |
| `mp4`        | The result is a change over time, or it depends on the order of the steps. | A page turn, a navigation, a scroll, a loading state.    |
| `output`     | The result is text from a command or an API call, with no screen.          | `mycli invite qa@example.com` prints `Pending`.          |

1. Encode each clip with `ffmpeg -i <clip> -c:v libx264 -pix_fmt yuv420p -movflags +faststart <file>.mp4`, because browsers do not play other H.264 formats.
2. If the MP4 is larger than 10 MB, encode it again with a higher `-crf` value, because GitHub rejects larger videos on free plans.

## Compare with the base commit

If the scenario changes a screen or a behavior on the base commit, make a before and after block. If the screen or the behavior is new, skip this section.

1. Use the same kind for both files. Use `output` for text and `screenshot` for a screen. Use `mp4` only if one frame cannot show the change, because a video takes more time and more disk space.
2. Name the before file `<N>-before-<short base SHA>-<screen>`. If that file exists in `.evidence/`, reuse it, because the base commit has not changed. Then skip steps 3 and 4.
3. Build and start the base commit in a second worktree. Capture the before file there, with the same steps.
4. Stop that product, and remove that worktree.
5. For the after file, use the file of the result if it has the same kind. Otherwise, capture it at the branch head.

## Write the caption

1. For **Expected**, copy the `Then` or `And` line word for word.
2. For **Actual**, open the file, or one frame of the video, and write what you see. Do not copy the test result, because a test can pass on the wrong screen. To get a frame, run `ffmpeg -ss <seconds> -i <video> -frames:v 1 <frame>.png`.
3. If Actual differs from Expected, report the scenario as `FAIL`, even if its test passes.
4. If a result has no file, delete Actual from its caption.

## Store the files

1. Put each file in `.evidence/` at the root of the worktree. Start each file name with the scenario number, because 2 scenarios can use the same name.
2. Write one block for each `automated` scenario and each device scenario from this template. Delete each part that the scenario does not use.

<manifest-template>

```markdown
### Scenario <N>: <Name>: <PASS or FAIL>

Reason: <the reason, only for FAIL>

**<The result, in 3 to 7 words>**

- Expected: <Expected>
- Actual: <Actual>

<evidence>

**Before and after: <what changed>**

Before:

<evidence>

After:

<evidence>
```

</manifest-template>

3. Write `<evidence>` in its own paragraph, because `gh --attach` turns a video inside a paragraph into a plain link.

   | Kind                  | `<evidence>`                                      |
   | --------------------- | ------------------------------------------------- |
   | `screenshot` or `mp4` | `![<what it shows>](./.evidence/<file>)`          |
   | `output`              | A code block with the text of the file.           |
   | No file               | `no evidence: <reason>`                           |

4. Write one result for each `Then` and `And` line. If results share a file, write the evidence once, after the last of those results.
5. If the after file is the file of a result, delete the evidence from that result. Each file shows once.
6. If you are a QA sub-agent, report the block. Otherwise, replace `.evidence/manifest.md` with each block of the last QA round, in scenario order. Write the final status in each heading.

**Done when:**

- Each `Then` and `And` line of each `automated` and device scenario has a result in the manifest with evidence or `no evidence: <reason>`.
- Each file in the manifest exists, and each result with a file has an Actual that was written from that file.
- Each MP4 is `yuv420p` and at most 10 MB.
- Each before and after block has 2 files of the same kind.
- No worktree at the base commit remains.
