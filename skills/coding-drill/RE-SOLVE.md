# Re-solve mode

A **Re-solve** is a new Drill on a problem that the user attempted before, with a ladder of hints. It gets a new file, so the old Drill stays unchanged.

1. If the user named a problem, use the newest file in `./practice/coding/` with that `problem`. If no file has it, tell the user to run `/coding-drill <pattern>` or `/coding-drill cold`, and stop.
2. If the user named no problem, run `python3 scripts/drills.py resolve`. Use the file in `target`. If `target` is `null`, ask the user for a problem number.
3. Take the problem, the title, the URL, the pattern, the difficulty, and the limit from that file.
4. Run `date "+%Y-%m-%d %H:%M:%S"`. Keep the output as the start.
5. Give the user the problem number, the title, the URL, and the limit. Give the cause and the reason from the earlier file.
6. Tell the user to ask for a hint if they are stuck, and to come back with the code, the tests passed out of the total, and the first failing case.
7. When the user asks for a hint, run `date "+%Y-%m-%d %H:%M:%S"`. If the next rung of this ladder is open, give it. Give 1 rung for each request.

   | Rung | Opens                                   | Give                                                                  |
   | ---- | --------------------------------------- | --------------------------------------------------------------------- |
   | 1    | Any time                                | A question or an observation that points at the cause of the earlier Drill |
   | 2    | 10 minutes after rung 1                 | The key step of the solution, in words, with no code                   |
   | 3    | 10 minutes after rung 2                 | The full solution, with code and its time and space complexity         |

8. If the next rung is not open, tell the user the minutes until it opens, and give no hint. The 10 minutes of work between rungs is the practice.
9. When the user reports, run `date "+%Y-%m-%d %H:%M:%S"`. Subtract the start, and round up to whole minutes. If the user gives the minutes, use them.
10. Set `hints` to the highest rung that you gave. Default: `0`.
11. Skip the Judgment phase. Go to the Record phase in `SKILL.md`.

**Done when:** you have the start, the code, the tests, the minutes, the first failing case or `none`, and each hint that you gave.
