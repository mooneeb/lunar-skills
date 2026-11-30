# Learner profile

A **learner profile** is a file that says how one user learns. The `teach` skill decides what to teach. The profile decides how to present it, and wins each conflict on presentation.

## Find the profile

1. Read `LEARNER-PROFILE.md` in the parent workspace.
2. If that file does not exist, read the `Learner profile:` line in the topic's `NOTES.md`.
   - If the line gives a path, read the profile at that path.
   - If the line says `none`, teach without a profile, and skip the rest of this file.
3. If there is no file and no line, ask the user to choose 1 of these:

| Choice    | Action                                                                                                                    |
| --------- | ------------------------------------------------------------------------------------------------------------------------- |
| Path      | Read the profile at the path that the user gives. Write `Learner profile: <path>` in `NOTES.md`, relative to the topic folder. |
| Interview | Interview the user, and write `LEARNER-PROFILE.md` in the parent workspace. Use [LEARNER-PROFILE-FORMAT.md](./LEARNER-PROFILE-FORMAT.md). |
| None      | Write `Learner profile: none` in `NOTES.md`. Teach without a profile.                                                     |

**When it does not apply:** the profile is `none`.

## Use the profile

1. Follow the profile in each lesson, reference document, asset, and chat explanation.
2. After each lesson, run the steps in the `Rules` section of the profile. If the profile has no `Rules` section, do not change the profile.
