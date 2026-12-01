---
name: changelog
description: Add or edit entries in changelog.mdx, the public "What's new" page. Use when a month's features are documented, when asked to update the changelog, or when reviewing what may go into it.
---

# Changelog

`changelog.mdx` is a public page for Dataleap's customers. It says what they can do now, not what engineering did.
The model is Langdock's changelog (https://langdock.com/changelog): a date on the left, short entries on the right.

## Format

- One `<Update label="Nov 23, 2026">` per week, newest first. The label is the Monday the week starts, written `Mon D, YYYY`. It is the only thing on the left: no `description`, no `tags`. Skip weeks with nothing to report.
- Each change is `### Title` + one or two short sentences + `See [Page Title](/path).` Use the page's current title as link text.
- Titles are short and say what the user gets ("Move agents into a team"), not the internal name of the work.
- Bold only UI labels, copied from the product. Never "interface", "login", or "Shared account" (see AGENTS.md and CLAUDE.md).
- One `### New integrations` entry per week: the integration names in one sentence, no link needed.
- No screenshots, no "we", no exclamation marks.

## What goes in

Only features an external user or admin can see and use, once every organization has them.

- **Date** a change by the week every organization got it: the week its PR reached tahoe `main`, or the week its rollout flag was removed if it shipped behind one. Not the first merge of a flagged feature.
- **Source:** tahoe `main` (`/Users/jan/Documents/dataleap/tahoe/code`, read a pinned commit with `git show <sha>:<path>`; never the working tree). Check merged PRs and flag removals for the week, and the docs pages that document the feature.
- Every entry links to a docs page that documents it. If no page covers it yet, document it first or leave it out.

## What stays out

- **Security fixes and vulnerability-related changes**, even after they're fixed. Never describe what was exploitable.
- **Sensitive or internal features:** impersonation or "log in as" tools, support/staff-only access, internal admin consoles, debugging or ops tooling, Dataleap-internal roles.
- Features behind a rollout flag, betas for single customers, and anything only some organizations have.
- Bug fixes in general, refactors, performance work, infrastructure, migrations, model-provider plumbing, and pricing internals.
- Features the docs deliberately leave out (see `docs-plan/research.md`, "Left out on purpose"): for example Memory, Agent map, Leaderboard, the Impact tab, Remote Access, Chat mode.
- Customer names, internal ticket or PR numbers, ADR numbers.

When unsure whether something is sensitive or customer-facing, leave it out and ask Jan.
