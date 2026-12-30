---
name: backlog
description: Record, list and work deferred items of a repository, one file per item, kept outside Git in the user's home folder. Use when the user says "backlog", "бэклог", "в бэклог", "запиши на потом", "что в бэклоге", "беклог", "запиши в беклог", "що в беклозі", "add to backlog", "check backlog", or when work turns up something real that is not being done now, including a decision never to do it.
argument-hint: "[slug]"
---

# Backlog

Work that is real but not being done now, or a decision never to do it. These are the user's private notes. They never replace an issue in the tracker and never appear in a pull request or comment unless the user asks.

## Where

`~/.copilot/backlog/<repo>/`, one file per item. `<repo>` is the folder name of the main checkout: the parent of the path printed by `git rev-parse --path-format=absolute --git-common-dir`, so all worktrees share one backlog. Create the folder with the first item. Never store items inside the repository.

## Item

`<slug>.md`, in lowercase Latin letters, digits and hyphens, named after the problem:

```markdown
---
worth: later
where: src/index.ts:120
added: 2026-12-30
---
# Index refresh is slow on a cold cache

What is wrong, how it showed up, what was tried. As short as it can be.
```

- `worth`: `yes`, `later` or `no`. `no` means never: it stays so that nobody rediscovers it.
- `where`: path and line, or an issue key. Leave it out if there is no single place.
- `added`: the date it was first recorded. Never change it.

Never write tokens, passwords, personal data or customer data into an item.

## Add

1. When the user asked for it, write the file. When you found the item yourself, offer it in one line and write only after a yes.
2. List the folder first. If the same problem is there, sharpen that file instead of adding a second one.
3. Say the path. Then return to the current task.

## With a slug

Read that one file. Check that `where` still says what the item claims, and say if it is stale. Then show, one line each: what it is, effort, what else the change can touch, who is affected. Recommend fix, keep, file as an issue, or drop, and ask.

## Without an argument

Show every item in one line: `yes`, then `later`, then `no`, oldest first inside each group. Recommend one to take now and ask.

## Finishing

- Reading the backlog is not permission to work on it. Start only after the user chooses.
- When the fix is accepted, or the user drops the item, move the file to `done/` in the same folder. Do not delete it.
