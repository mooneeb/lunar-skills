---
name: pr
description: 'Write the body of a pull request. Use when you open, create, or update a pull request, or when the user says "open a PR", "write the PR body", or "PR description".'
metadata:
  source: https://github.com/mattpocock/skills/tree/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/pr
  owner: Matt Pocock
  repo: https://github.com/mattpocock/skills
  credits:
    skill: show-me
    author: Dex Horthy
    organisation: Humanlayer
    url: "https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md"
---

A **PR body** is the description of a pull request, written for a reviewer who has the diff. This skill writes the body file and each media comment, not the pull request.

**When it does not apply:** the user writes the body. Pass the user's text to `--body-file` with `<!-- pr-skill -->` added as the last line.

1. Read the inputs. Default: what the caller passed. If the caller passed nothing, use the user's request and `git diff <base>...HEAD`.
2. Find the base. Default: the base that the caller passed. If none, use `origin/HEAD`, or `main` if `origin/HEAD` is not set.
3. If the user asks for the repository's PR template, fill `.github/pull_request_template.md` and skip step 4. Otherwise, use the template below.
4. Fill the template. Follow the section rules below. Delete each section that has nothing to say.
5. Replace each secret in the body with `<redacted>`: keys, tokens, passwords, private keys, `.env` values, and home-directory paths such as `/Users/<name>/`. Review findings quote code, so a secret can reach a public PR here.
6. End the body with the line `<!-- pr-skill -->`. A hook blocks `gh pr create` and `gh pr edit` on a body file without this line.
7. Save the body to `PR_BODY.md` in the folder that `git rev-parse --absolute-git-dir` prints. In the `gh pr create` or `gh pr edit` command that follows the Reply, pass the absolute path to `--body-file`, because the hook does not expand `$(...)`. If `gh pr create --help` does not list `--attach`, delete each `.evidence/` link from the body, and report `gh has no --attach`. If the body links a file in `.evidence/`, pass each one with `--attach <file>` in the same `gh` command. Run that command from the root of the worktree. `gh` looks for each linked file next to the body file, and then in the current folder.
8. After that `gh` command, post 1 comment for each media problem in the Reply with `gh pr comment <number> --body '<comment>'`. A reviewer does not see the Reply, so the comment tells them why the media is missing.

   | Media problem        | Comment                                                                                                          |
   | -------------------- | ---------------------------------------------------------------------------------------------------------------- |
   | `no saved recorder`  | No video evidence: this repo has no saved recorder on the machine that wrote this PR. Run `/setup-skills` to choose one. |
   | `no ffmpeg`          | No video evidence: `ffmpeg` is not installed on the machine that wrote this PR. Run `/setup-skills` to install it. |
   | `gh has no --attach` | No screenshots or video: the `gh` that opened this PR cannot attach files. Update `gh` to add them.               |

**Done when:** each section left in the body has content from the inputs or the diff, the body has no secret, each image or video link in the body names a file that the Reply lists for `--attach`, and the last line of the body is `<!-- pr-skill -->`. After the PR exists, each media problem in the Reply has 1 comment on the PR.

**The test:** From the body alone, without the diff, can a reviewer say what changed, why, and what proves it works?

<pr-body-template>

```markdown
Closes #<issue>

## Why

<the problem, in 1 to 3 sentences>

## Summary

<diagram, diff-sketch, or tree>

## Evidence

- **Before:** <screenshot/output/failing test run>
  **After:** <screenshot/output/passing test run>

## Unfixed findings

| Reviewer | Severity | Finding | Reason not fixed |
| -------- | -------- | ------- | ---------------- |

**Open critical:** <each item, or none>

## Merge danger

**Door:** <one-way or two-way>

<optional: description>

**Blast radius:** <one-word description>

<optional: potential ramifications of merge>

<!-- pr-skill -->
```

</pr-body-template>

## Sections

Start each section with its point. Write at most 3 sentences of prose in each section. Use the user's domain language from `GLOSSARY.md`.

### Closes

Write one line for each issue. If the base is the default branch, write `Closes #<issue>`. Otherwise, write `Part of #<issue>`, because GitHub closes an issue only on a merge into the default branch.

### Why

State the problem that the change solves, not the list of changes. Take the problem from the issue with `gh issue view <issue>`. If there is no issue, take it from the user's request.

### Summary

Pick the smallest view that makes the key point clear. Use the row that fits the point, and copy the shape of its example below.

| If the point is                                                                     | Use                                                           |
| ----------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| logic or an algorithm                                                               | pseudocode                                                    |
| the order of calls at runtime                                                       | a call tree                                                   |
| UI structure, with the state and module boundaries that matter                      | a component tree                                              |
| which file does what, or a broad refactor                                           | a shallow file tree                                           |
| how components, control, or data move between parts                                 | a Mermaid diagram                                             |
| what changes, in a shape that already exists                                        | a `diff` of one of the views above, in the shape of the topic |
| a block that is mostly new, whose omitted context hides ownership or order, or that the reviewer copies | the whole block                  |

<summary-example>

#### Pseudocode

```text
on(save)
  if content is unchanged
    return cached result
  write new content
  return fresh result
```

#### Call tree

```text
submitForm
  createSession
    persistPrompt
    launchAgent
  navigateToSession
```

#### Component tree

```text
<SessionPage> (apps/example/src/routes/session.tsx)
  useSessionEvents()
  <SessionToolbar>
    <RunSkillButton> (packages/ui)
```

#### File tree

```text
src/
├── commands/       # parses user actions
├── sessions/       # owns session state
└── transport/      # sends API requests
```

#### Mermaid

```mermaid
sequenceDiagram
    participant User
    participant UI
    participant Daemon
    User->>UI: choose command
    UI->>Daemon: send expanded prompt
    Daemon-->>UI: stream result
```

#### Diff

For a component change:

```diff
 <SessionPage>
   useSessionEvents()
   <SessionToolbar>
+    <RunSkillButton />
   <SessionTimeline>
+    <SkillResultCard />
```

For a file-layout change:

```diff
 src/
 ├── commands/
+│   └── show-me.ts       # expands the slash command
 ├── sessions/
-└── transport.ts
+└── transport/
+    ├── client.ts
+    └── stream.ts
```

For a call-tree or call-stack change:

```diff
 submitForm
   createSession
     persistPrompt
+    expandSkillMention
     launchAgent
-  navigateToSession
+  navigateToSession
+    subscribeToEvents
```

For a state or control-flow change:

```diff
 on(save)
-  write content
+  if content is unchanged
+    return cached result
+  write new content
+  invalidate cache
```

#### Whole block

```ts
function expandSkill(command: string): string {
  const skillName = command.slice(1);
  return `use the ${skillName} skill`;
}
```

</summary-example>

#### Guidance

Place each visual next to the short text it supports. Keep only the calls, files, props, states, and boundaries needed to answer the user's current question or the options to resolve the current discussion point.

You may use one of these, you may use several, it is unlikely you will use all of them. Use your judgement and don't overwhelm the user.

### Evidence

Show concrete evidence that each change works, as a before and after. For each change, use the first row that fits.

| If                           | Show                                                                          |
| ---------------------------- | ----------------------------------------------------------------------------- |
| the change shows on a screen | a screenshot, or a video if the result happens over time. Read `EVIDENCE.md`. |
| a test covers the change     | the output of the test                                                        |
| a command shows the result   | the command and its output                                                    |

For a test, sketch what it checks in pseudocode. Quote its output failing on the base branch and passing on your branch. If the test is new, copy only its file into a temporary worktree at the base, run it there, and then remove that worktree.

### Unfixed findings

Write this section only if the caller passed unfixed findings or items in `open_critical`. Write one table row for each unfixed finding. Copy the `open_critical` items as given.

### Merge danger

Write whether the change is a one-way or a two-way door. You can walk back through a two-way door, but not through a one-way door. A PR that is cheap to roll back is lower risk. Examples of one-way doors are a migration that drops data, a published API or package, and a message already sent to users. These examples are not a full list, so judge each change on its own.

The blast radius is what the change can break if it goes wrong. Examples are a layout shift, a breakage for consumers of an API, and a screen that no longer fits on mobile. Give its size in one word, such as `small`, `medium`, or `large`. Use the optional line below it for what a reviewer must check after the merge.

**Reply:**

- The path of the body file.
- The template: `PR_SKILL` or `REPO_TEMPLATE`.
- Each kind of secret that you redacted, or `none`.
- Each file to pass with `--attach`, or `none`.
- Each media problem: `no saved recorder`, `no ffmpeg`, `gh has no --attach`, or `none`.
