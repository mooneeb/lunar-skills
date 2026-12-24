# lunar-skills

Agent skills I've written, or reworked from other people's skills.

| Skill | What it does |
|---|---|
| [skill-writing-for-agents](skills/skill-writing-for-agents) | Write a new agentic skill, or change an existing skill after an observed failure. Needs `general-writing-for-agents`. |
| [general-writing-for-agents](skills/general-writing-for-agents) | Rules and a glossary for writing AGENTS.md, CLAUDE.md, and other docs that agents read. |
| [create-tickets](skills/create-tickets) | Split a spec into the fewest tracer-bullet tickets that each fit the smart zone of one agent session, and publish them to the ticket tracker of the repo, with blocking links. |
| [teach](skills/teach) | Teach the user a new skill or concept, within this workspace. |
| [recall](skills/recall) | Turn source material that you already study into an HTML recall outline for revision, checked against the source by a separate sub-agent. |
| [behavioral-drill](skills/behavioral-drill) | Run one timed behavioral interview drill: ask a question, then judge the dictated transcript against a fixed rubric, quoting the evidence for each line. |
| [code-review-ensemble](skills/code-review-ensemble) | Review the code changes on the current branch with the latest Claude Opus and GPT Sol over a limited number of rounds, keeping only blockers and major defects with repro steps. |
| [implement-and-review](skills/implement-and-review) | Implement one ticket or spec on its own branch, review it with `code-review` and `code-review-ensemble`, and open a pull request. |
| [setup-skills](skills/setup-skills) | Set up a repo's ticket tracker, labels and domain docs for the engineering skills. |

## Install

Clone the repo and link the skills you want into your agent's skills folder:

```sh
git clone https://github.com/mooneeb/lunar-skills.git
ln -s "$PWD/lunar-skills/skills/skill-writing-for-agents" ~/.claude/skills/skill-writing-for-agents
ln -s "$PWD/lunar-skills/skills/general-writing-for-agents" ~/.claude/skills/general-writing-for-agents
```

Some skills mention [Matt Pocock's](https://github.com/mattpocock/skills) `grilling`, `to-tickets`, `tdd`, and `code-review` skills. Install those from his repo if you want them.

## Credits

- `teach` is reworked from [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/teach) (MIT, © Matt Pocock). His license is in [skills/teach/LICENSE](skills/teach/LICENSE).
- `create-tickets` is reworked from Matt Pocock's [to-tickets](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-tickets) (MIT, © Matt Pocock). His license is in [skills/create-tickets/LICENSE](skills/create-tickets/LICENSE).
- `implement-and-review` is reworked from Matt Pocock's [implement](https://github.com/mattpocock/skills/tree/main/skills/engineering/implement) (MIT, © Matt Pocock). His license is in [skills/implement-and-review/LICENSE](skills/implement-and-review/LICENSE).
- `setup-skills` is reworked from Matt Pocock's [setup-matt-pocock-skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/setup-matt-pocock-skills) (MIT, © Matt Pocock). His license is in [skills/setup-skills/LICENSE](skills/setup-skills/LICENSE).
- `general-writing-for-agents` is reworked from Matt Pocock's [writing-for-agents](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents) (MIT, © Matt Pocock). His license is in [skills/general-writing-for-agents/LICENSE](skills/general-writing-for-agents/LICENSE).
- `general-writing-for-agents` includes `UNSLOP.md`, adapted from Lauren Tan's [unslop](https://github.com/cursor/plugins) (MIT). The license is in [skills/general-writing-for-agents/UNSLOP-LICENSE](skills/general-writing-for-agents/UNSLOP-LICENSE).

## License

[MIT](LICENSE), except where a skill folder has its own license file.
