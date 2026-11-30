---
name: docs-pr
description: Write a docs PR description and its claims table. Use when opening a docs PR, and again whenever an open PR's pages change.
---

# Docs PR

The description is read twice: by a person deciding whether to merge, and by `docs-loop`, which proves the claims table row by row. Write these sections in this order, and keep the headings exact, because the loop finds them by name. Leave out a section that has nothing in it, except Claims and Files changed.

Keep the line that says who approved or requested the change above the first heading, and any bot footer below the last section, as they are.

## What changed for the user

What the product does now, and what the pages said before. Then one bullet per page, and a last line linking the product PRs or commits.

## Claims

A **claim** is one statement about the product that a reader could act on and find false: a label, a place, a permission, a number, a result. List every claim the added or changed sentences make, one per row. A sentence with two facts makes two rows, each in the sentence's own words as far as they go. Past ten rows, wrap the table in `<details>`.

This section replaces a "Source" list.

```
Read at tahoe `main` <full sha>

| ID | Claim | Page | Visible when | Evidence |
| --- | --- | --- | --- | --- |
| C1 | Hover over **Recent** and click **+** ("Create a new agent") to start an agent. | introduction/getting-started.mdx | Hover or focus on wide screens; sidebar expanded | frontend/src/routes/(app)/-components/app-sidebar.tsx:508 |
```

- **Claim**: the statement as the page words it, or shortened in a long table without dropping a condition. When the code shows it false, correct the page first. When it holds except in some case, put the case on the page, or under Left out on purpose with the reason.
- Labels inside the claim are copied from the source, in bold or quotes.
- **Visible when**: hover or focus, agent role, organization role, plan, rollout flag, organization or personal account, the data it needs. For something the product does by itself, when it happens. Write `always` after checking each one, and `not checked` otherwise.
- **Evidence**: the line that decides it, as `path:line` from the repo root at that commit. One line is enough unless the screen and the backend each decide part of it. In a long table, define short names for repeated folders above it.

Read the rows at one commit. When you read a row again later, read all of them again and change the commit. IDs stay: a new claim takes the next number, and a removed one leaves a gap. A later revision adds rows to this table instead of starting a second list.

The table is the author's reading. After `docs-loop` has checked it, one line above the table says so: `Checked by docs-loop at <sha>`. Remove the line when a row changes afterwards.

## Left out on purpose

Each thing a reader might expect here and won't find, with the reason: undecided, behind a rollout flag, another PR's page. The loop treats these as settled, so one that is still open goes under Needs confirmation instead.

## Overlap with other open PRs

Each open PR that touches the same files, and whether `git merge-tree --write-tree` merges the two cleanly. Skip conflicts the other PR already has with `main`.

## Files changed

The output of `gh pr diff --name-only`, one line each.

## Needs confirmation

Only what a person has to decide, each as a checkbox with its default. A fact the code settles is a claim, so it goes in the table. Tick an item when it is answered, and say who answered.
