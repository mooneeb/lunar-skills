# Video

A **video** is a narrated MP4 that a lesson embeds. The `explainer` CLI makes it from a script and a set of animated scenes. Each topic sets its own video plan in `NOTES.md`, because the right use of video changes by user and by topic.

**When it does not apply:** the `Video plan:` line in `NOTES.md` says `never`.

## Tools

If `NOTES.md` has no `Video plan:` line, run `explainer doctor` before the Plan questions.

1. If it exits with code 0, continue to Plan.
2. If the `explainer` command is missing, tell the user that the CLI is not installed. Write `Video plan: never (CLI not installed)` in `NOTES.md`. Teach text lessons. To turn video on later, the user deletes that line.
3. If it reports a missing tool, show the user its install commands. Then ask the user to choose 1 of these:
   - Install: run the commands after the user approves them. Then run `explainer doctor` again.
   - No video: write `Video plan: never (tools missing)` in `NOTES.md`. Teach text lessons.

## Plan

If `NOTES.md` has no `Video plan:` line, ask the user these 2 questions in one message. If the learner profile answers a question, offer its answer as the default.

1. When does a lesson get a video? The choices are never, the opening map lesson, a concept that the user missed twice, every lesson, or a rule from the user. The opening map lesson is the first lesson in a topic, whatever its scope.
2. Which way does the video join the lesson?

| Way         | Lesson shape                                                                                                  |
| ----------- | ------------------------------------------------------------------------------------------------------------- |
| Clips       | 2 to 4 clips of 1 to 3 minutes. Each clip goes above the text and the exercise that it introduces. The default. |
| Overview    | 1 video of 6 minutes or less, at the top of a normal text lesson.                                             |
| Replacement | 1 video holds all the explanation. The page keeps the exercises, a short summary, and the sources.            |

Write the answers in `NOTES.md` as `Video plan: <when>, <way>`.

**Why:** Mayer's segmenting principle and Guo, Kim and Rubin's 2014 edX study both favor short segments. Clips are the default for that reason.

## Build

Name each video folder after the lesson file without its number and extension. For clips, add `-<n>`, such as `./videos/caching-basics-2/`.

1. If `NOTES.md` has no `Video voice:` line, run `explainer voices`. Pick the voice that fits the topic, and write `Video voice: <name>` in `NOTES.md`. Use that voice for each video in the topic.
2. Run `explainer init ./videos/<name> --voice <voice>`.
3. Write the narration in `scenes.json`, one entry per scene. Take each claim from the lesson's sources, as the lesson text does.
4. Write the animations in `scenes.tsx`. Draw each step that the narration names.
5. Choose 1 to 3 moods that fit the tone of the video. Run `explainer music ./videos/<name> --feel <moods>`. Pick the track whose description and instruments fit the video best. Run `explainer music ./videos/<name> --pick "<title>"`.
6. Run `explainer narrate ./videos/<name>`, then `explainer stills ./videos/<name>`.
7. Look at each PNG in `./videos/<name>/build/stills/`. If a still has overlapping or cut-off text, or misses what its narration names, fix `scenes.tsx`. Then run `explainer stills ./videos/<name>` again.
8. Run `explainer render ./videos/<name>`. The render writes `./videos/<name>.mp4`.
9. Embed the video in the lesson with `<video controls preload="metadata" src="../videos/<name>.mp4">`. Delete the lesson text that the video repeats.
10. In the topic's learning record, write if the user answered the exercise after each video correctly. The learner profile uses this to test the way.

**Done when:** each video in the plan for this lesson renders, and the lesson embeds each one.
