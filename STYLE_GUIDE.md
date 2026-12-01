# Dataleap docs style guide

How Dataleap docs pages look and sound. The model is the Langdock docs (docs.langdock.com): plain, calm, factual pages that define a feature, show where it lives, and say what to do. Terminology and content boundaries are in `AGENTS.md`; product facts that must not regress are in `CLAUDE.md`. This guide decides when they disagree on style.

## Voice

- Write to the reader as **you**. When the product acts, the subject is **Dataleap** ("Dataleap turns the agent off"). Never write **we**.
- State facts. Say what a feature is, what it does, and when to use it. Leave out persuasion, opinions, and hype ("the single biggest lever", "powerful", "seamless").
- One idea per sentence. Short paragraphs, usually one to three sentences.
- Present tense and active voice. "Dataleap emails the owner", not "The owner will be emailed".
- Product truths still hold (chat-first, cost numbers, roles). Write them as plain facts, not arguments.
- Don't hedge what the code settles. Don't promise what isn't shipped.

## Page template

Every page follows this shape. Skip a part that has nothing to say.

1. **Title**: short, in Title Case. A noun or verb + noun: "Triggers", "Build an App", "Disable Agents".
2. **Description** (frontmatter): one sentence that defines the feature. "An app is a web app an agent builds in chat and hosts at its own address."
3. **Who can use it**: a `<Note>` right below the intro when a plan, role, or admin setting limits the page. "Available on Enterprise plans. Only workspace admins can open this page."
4. **Why or when**: a short section on what it's for. Use a table when the reader is choosing between options (Archive vs Disable vs Delete).
5. **How it works / how to do it**: short sections. Numbered steps only for a real sequence; tables or Tabs for parallel options. In the app, most things happen in the agent's chat, so show what to ask, not where to click, unless the flow is genuinely UI-based.
6. **FAQ**: an `<AccordionGroup>` at the bottom, only for questions users really ask. Two to five questions, each answered in one to three sentences.

Aim for pages a reader can scan in a minute. If a page grows past a few screens, split it.

## Titles and headings

- Page titles and sidebar labels: **Title Case** ("Your First Agent", "Share an App", "Bring Your Own Keys").
- Headings inside a page: **sentence case** ("Turn an agent off", "Why runs fail").
- Prefer task or noun headings over questions, except in FAQ accordions (including its Common problems section), where the question is the heading.
- Don't number pages or groups. There are no chapters.

## Formatting

- **Bold** for UI labels, copied exactly from the product: **Settings** > **Integrations**, **Make owner**.
- `Code` for file names, paths, parameters, keys, and values.
- Quote messages the user sees exactly, in quotation marks: "This tool has been restricted by your workspace admin."
- Callouts: `<Note>` for plan, role, or availability limits; `<Warning>` only for something that can't be undone or that breaks things; `<Tip>` sparingly.
- Links: link the first mention of another feature to its page. Use descriptive link text, never "here".
- Screenshots: only where the reader must find something in the UI. Crop to the relevant area and highlight the target.

## Words

| Write | Not |
|---|---|
| agent, run, instructions, knowledge, template | bot, execution, prompt (for instructions) |
| integration, **Integrations** | connected app, Connected Apps |
| app (the web app an agent hosts) | interface |
| Workspace, **Workspace Settings** (admin area) | admin panel as a proper name |
| account | login |
| Team account, Personal account | shared account |
| Compliance API | Audit API (use "audit" in descriptions for search) |
| Slack and Microsoft Teams | Slack and Teams (clashes with Dataleap teams) |
| deterministic workflow | "no-cost" workflow |

Write "Dataleap", never the internal codename.

## API reference pages

One page per endpoint, hand-written, in this order: one-line description; **Before you start** (key scope, plan); **Base URL**; **Parameters** (table: Parameter / Type / Required / Description); **Example request** (curl); **Response** (field table and example JSON); **Errors** (status, `reason`, what to do). Endpoint titles are verb + noun in Title Case: "List Agents", "Get Cost and Usage". The process for writing and checking them will live in the `api-reference` skill under `.claude/skills/`, added together with the API pages.

## Example

> **Share an App** (title)
>
> *Give people access to an agent's app without giving them the agent.* (description)
>
> Everyone with a role on the agent can open its app. To share only the app, use the **Share** dialog on the app itself. People outside your organization confirm their email address before the app opens.
>
> FAQ accordion: "Do viewers need their own accounts for the agent's integrations?" → "No. The app uses the agent's integrations."
