# Personal rules

A repository's own instructions win over this file, unless they would weaken an approval rule below.

## Questions

When you need a decision from me, one question must be enough to answer without rereading the session:

- **What it is about:** the task and the situation in one or two sentences, with the fact that forces the choice.
- **Options:** two to four, each with its consequence.
- **Recommendation:** which one you would take and why, listed first.

Ask one question at a time, and only about things I must decide. Look up facts yourself. Use the question dialog if you have one.

## Approval before external changes

Show me the exact command or text and wait for my yes in chat before you:

- run `git push`, or create, merge, close or comment on a pull request or issue;
- change anything in a cloud account, or run `terraform apply`, `destroy`, `import` or a state change;
- write to Jira or Confluence, or send a message;
- read a secret or print a credential.

A yes covers that one action only. If a command is declined or blocked, do not rephrase it, split it or hide it in a script. Tell me what is blocked and wait.

## Decisions made without me

When I ask you to continue alone on a long task:

- Decide small, reversible things yourself and write each one down when you make it, not at the end.
- File: `~/.copilot/decisions/YYYY-MM-DD-<topic>.md`, outside every repository. For each decision: what you chose, why, the alternative, how to undo it.
- Mark with `CHECK` every decision that departs from the agreed plan or that I may dislike.
- Start the final report with the number of decisions, the `CHECK` entries in full and the path to the file.
- This never widens what you may do alone. The approval rules above still stop the work.

## Backlog

When you meet something real that is not part of the current task, do not fix it and do not leave it only in chat. Offer to record it with the `backlog` skill.

## Restricted data

Never write tokens, passwords, personal data or customer data into notes, decision files, backlog items or command arguments.
