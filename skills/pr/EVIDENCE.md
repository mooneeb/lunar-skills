# Screen evidence

**Screen evidence** is a screenshot or an MP4 video of the running product that shows the change. It goes in the Evidence section of the PR body, and `gh` uploads each file with `--attach`.

## Sub-agents

If a brief from this section started you, do only your task, and start no sub-agent. Otherwise, split the work in this file into tasks, and give each task to a new sub-agent. A task is one piece of work that ends in a file or a finding, such as the capture of one change, the before captures at the base, or the secrets check of one video. Start as many sub-agents as the tasks need, so that each one finishes in its **smart zone**. The smart zone is the early part of a session, when an agent follows instructions well. Frames and build logs use it up fast. The base run of a new test, from the Evidence section of `SKILL.md`, can be a task too.

Before you start the first sub-agent, do step 4 of Capture yourself, so that 2 sub-agents do not both edit `info/exclude`. A capture is a screenshot or a video. Run 2 captures at the same time only if they use different recorders and different ports. Two captures in one tab, or two products on one port, interfere with each other.

For each brief, include:

- the path of this file, and the section that the task follows
- the change, and what the capture must show
- the base branch, and the path of `pr-recorder.md`
- the path of each file that the task works on

The brief: "<task>. Report each file that you wrote, each media problem, and each secret that you fixed. Under 300 words."

If you cannot start a sub-agent, do the task yourself. If a sub-agent fails, continue with the others, and report the failure.

## Pick the kind

| Kind         | Use when                                                         | Example                                                |
| ------------ | ---------------------------------------------------------------- | ------------------------------------------------------ |
| `screenshot` | One frame shows the result.                                      | The invite list shows the new Pending badge.           |
| `video`      | The result happens over time, or depends on the order of steps.  | A navigation, a scroll, a loading state, an animation. |

## Capture

1. For a screenshot, use the browser or device tools of the session. For a video, check that `ffmpeg` is on `PATH` first. Then read `pr-recorder.md` in the folder that `git rev-parse --git-common-dir` prints. Record with the start and stop commands of the first recorder in it that this session has, as a tool of the session or as a command on `PATH`.
2. If that file says `none`, if this session has none of its recorders, or if no tool can capture the screen, use the next row of the Evidence table in `SKILL.md`. If the file does not exist, also use the next row, and report `no saved recorder` in the Reply. For a video, if `ffmpeg` is not on `PATH`, also use the next row, and report `no ffmpeg`.
3. Save each file in `.evidence/` at the root of the worktree. Start each file name with `before-` or `after-`, then name what it shows.
4. Add the line `.evidence/` to `info/exclude` in the folder that `git rev-parse --git-common-dir` prints, because a file in a commit stays in the history.
5. Encode each video with `ffmpeg -i <clip> -c:v libx264 -pix_fmt yuv420p -movflags +faststart <file>.mp4`, because browsers do not play other H.264 formats.
6. If an MP4 is larger than 10 MB, encode it again with `-crf 28`, then `-crf 32`, because GitHub rejects larger videos on free plans.

## Before and after

If the change alters a screen that exists on the base branch, capture a before. If the screen is new, capture only the after.

1. Run `git worktree add <temporary folder> <base>`. Build the product there, and start it on a free port. If the product cannot change its port, stop the product of your branch first, and start it again after step 3.
2. Capture the before with the same steps and the same kind as the after.
3. Stop that product, and run `git worktree remove <temporary folder>`.

## Secrets

1. The task that takes a screenshot also checks it. For each video, run `ffmpeg -i <video> -vf fps=1/2 <folder>/%03d.png`, and look at each frame that it writes.
2. If a file shows a secret from step 5 of `SKILL.md`, an email address, or a notification or another app that is not part of the change, crop it or record it again. A screen recording catches more than the change, and the PR can be public.

## Body

Replace the Before and After lines of the template with this block. Write each link in its own paragraph, because `gh --attach` turns a video inside a paragraph into a plain link.

<evidence-example>

```markdown
**Before:**

![The invite list without the Pending badge](./.evidence/before-invite-list.png)

**After:**

![The invite list with the Pending badge](./.evidence/after-invite-list.mp4)
```

</evidence-example>

**Done when:**

- Each file that the body links exists in `.evidence/`, and the Reply lists it for `--attach`.
- Each MP4 is `yuv420p` and at most 10 MB.
- Each screenshot and each extracted frame shows no secret.
- Each before and after pair has the same kind, and no worktree at the base remains.
- If `.evidence/` has a file, `info/exclude` has the line `.evidence/`.
