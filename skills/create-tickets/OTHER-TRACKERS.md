# Other trackers

These steps post the approved drafts to a ticket tracker that is not GitHub and not local files, such as GitLab, Linear, or Jira etc.

1. Run `<the folder of this skill>/scripts/publish.sh --check <draft folder>`. If it exits with code 2, fix each problem that it names, then run it again.
2. Find how this tracker creates a ticket, a label, a parent link, and a blocking link. Use the tracker file in `docs/agents/` first, if it describes this tracker. For the rest, read the help of the CLI or the MCP tool.
3. Post the drafts in number order, because a blocking link needs a ticket that exists. The first line of the draft gives the title, `Status:` gives the label, and `Blocked by:` gives the blocking links. The text from the first `## ` heading is the body. Leave the draft number out of the title, and leave the `Kind:` line out of the ticket. If the label does not exist yet, create it. In each link, replace the draft number with the ID that the tracker gives.
4. If the tracker does not support labels, parent links, or blocking links, or if one fails, write it at the top of the body, such as `Blocked by: ENG-12`.
5. If a post fails, stop. Read the tracker to find which tickets exist, and tell the user. A second post can make a duplicate.
6. Read each ticket back.

**Done when:** each draft is exactly 1 ticket, and each ticket shows its title, body, label, parent, and blocking tickets, or you have its error.
