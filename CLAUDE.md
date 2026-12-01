# Claude context for the Dataleap docs

Read AGENTS.md first — it has the core project instructions and terminology rules. Page shape and voice are in `STYLE_GUIDE.md`. The approved restructure plan (Nov 2026) is `docs-plan/research.md`.
This file adds the working context from the docs rebuild (July 2026).

## Current state

- The full docs restructure lives on branch `docs-restructure` (PR against main). PR #1 (video series) and PR #2 (light-mode hotfix) are merged and live.
- Preview: `mint dev` on localhost:3000, hot-reloads on save. Verify with `mint validate` and `mint broken-links` before finishing.
- Simon has reviewed ALL chapters page by page (Jul 2026), including admin (rewritten from real admin-panel screenshots) and FAQ.
- Sharing decisions: locked templates are a section of `share/templates.mdx`; NO "sharing by copying" anti-pattern anywhere; no trigger-copy warning on `share/teams.mdx` (canonical stays on `agents/triggers.mdx`); Teams kept short and purpose-first.
- Admin tab (PR 4, Nov 2026): one page per admin area in six groups (Workspace, Integrations, Manage Agents, Usage & Billing, Models, Security & Governance; see `docs-plan/research.md`). Click paths start at **Workspace Settings** and name the real sidebar section (**Management**, **Usage & Billing**, **Models & Skills**, **Integrations**, **Chat Apps**); never **Controls**. API keys are canonical on `developer/authentication.mdx`. Never document the API keys' ready-made agent instructions (Jan).
- Upload limit is 50 MB for both a chat attachment and a Knowledge document (FAQ + add-knowledge, Aug 2026).

## Structure & storyline

**Restructure approved Nov 30 2026** (`docs-plan/research.md`, decisions from a grill session with Jan). Target: no chapters and no Video Series (videos are outdated); groups are plain feature names; Title Case page titles; Langdock-style page template and voice (`STYLE_GUIDE.md`). Ships as PRs: 1 layout, 2 plan, 3 User tab, 4 Admin tab, 5 Developer tab. The User tab (PR 3) lives in `introduction/`, `agents/`, `share/`, `apps/`, `mcp/` and `faq.mdx`; Admin pages stay in `admin/` until PR 4. Don't add chapter pages, chapter cards, or video links.

Navigation has three tabs (Nov 2026, modeled on Langdock's docs layout): **User** (Introduction, Agents, Sharing, Apps, MCP, Troubleshooting; no home page: Introduction starts with Dataleap's Philosophy, and `/` redirects there, Jan Nov 30 2026). Troubleshooting is the last group and holds ONE page, the FAQ (`faq.mdx`): its first section **Common problems** has the six fix-it accordions, then the FAQ sections (merged Nov 30 2026; `/troubleshooting` redirects to `/faq#common-problems`). Link problems as `/faq#common-problems`, **Developer** (`developer/`: MCP server with personal MCP keys, Dataleap API with admin API Keys), **Admin** (`admin/`). Sidebar anchors above the groups: **Changelog** (`changelog.mdx`, our own page) and **Status** (https://status.dataleap.ai). No language switcher, no Support link. Navbar = search + one **Back to app** button. Logo = the app's wordmark (`logo-light.svg`/`logo-dark.svg`, copied from the app's `frontend/public/logo-with-text.svg`).

Changelog: follow the `changelog` skill (`.claude/skills/changelog/SKILL.md`): Langdock-style, date-only left column, one `<Update>` per week labeled with its Monday (`<Update label="Nov 23, 2026">`, no description, no tags), one or two sentences per change, only features external users can see once every org has them; never security fixes or sensitive/internal features such as impersonation. Date a change by when every org got it (flag removal), not first merge. Add a week's entries when you document its features.
Old URLs redirect via `docs.json`; every page that moves in PR 3–5 gets a redirect.

## Voice & product truths (from Simon's reviews — do not regress)

- **Chat-first everywhere.** Users build, refine, connect, and give feedback in the agent's chat. Never write click-path instructions for things the chat does (the exception: genuinely UI-based flows like the Skills section, Settings > Integrations overview, Versions tab).
- **Sub-agents and PTC are theoretical concepts.** Dataleap applies them automatically; users can't create/skip them. The ONE user action: ask the agent "Would PTC make sense here?" / adjust intelligence levels.
- **Model tiers (updated Oct 2026):** Pro or Expert to build (setup starts on Pro; Basic is not available for setup) / Basic is the run default. Adjust by evidence, two paths: runs fine → stay on Basic (or lower a raised preset); misses info/times out → raise to Pro, then Expert.
- **Connections have two levels:** account-level connect (once, OAuth) + per-workflow permission activation (visible labels, as-small-as-possible set, **Approve all**). Dataleap handles minimal access — don't preach pruning to builders (admin page covers governance).
- **Triggers:** event-based OFTEN best (not "almost always"); universal rule = be as precise as possible. Copied agents carry triggers but they start DISABLED. No "one run per item" concept.
- **Skills:** ONE definition (the "reusable part of an agent" one, in the frontmatter description only). Create = from agent chat OR Skills section (Create in Chat / Create Manually / Import Skill) — shown as Tabs. Use = reference the skill explicitly in the agent. Share = Personal / Team / Org. Skills-vs-knowledge only as a short bottom note.
- **Apps (Oct 2026):** an app is a web app an agent builds in chat and hosts at its own address (**App** tab, one per agent; Chat-mode agents have none, deliberately not mentioned in the docs). Dashboards are documented only as a typical app use case, not as a separate feature (decision Nov 30 2026). An app shows current data, saves to the agent's database, and has buttons for everyone it's shared with. Viewers act with the agent's integrations. Every role on the agent, including **Can use**, opens its app (ADR 0093, Oct 2026); to give someone only the app, share it from the app's own **Share** dialog. App costs count as chat costs. Never say "interface" in the docs.
- **Teams and sharing (Oct 2026):** roles are **Can use** / **Can edit** / **Can manage** (the owning team gets a **General access** step instead: **Can edit** / **Can use** / **Can ask for access**, or hidden with **People invited to this agent**; Nov 2026, ADR 0147, tahoe #1348 + #1355. **No access** is gone from the product, and the UI never says Visible or Hidden in the Share dialog); "Use only" is gone from the UI. **Owner** (Nov 2026, ADR 0144) is a fourth role above Can manage that allows nothing more: one per team agent, always a member of the owning team, handed over with **Make owner**; the creator (or whoever moves an agent into a team) starts as owner. Alerts go to the owner and everyone granted Can manage by name, else to team admins. **Can use** opens the files linked in the person's own chat (and HTML files by link), but no Files list or Storage tab. Never write that Can use "sees its files". Never write "whoever created it gets Can manage". The roles page is `share/share-an-agent.mdx`; `/share/use-only` redirects there. Accounts in a team are a **Team account** (the team's; any team agent; never "Shared account") or a **Personal account** (someone's own, added to a team; the owner approves the named tools on each agent), chosen under **Who can use it?** (Nov 2026, ADRs 0149–0151; section on `agents/integrations.mdx`). Write "account", not "login". **Move to team** / **Move to personal** replaced Copy to team. Any member can create a team; the creator is its team admin.
- **Versioning replaced duplication:** restore via chat "Restore to this version" or Workflow → Versions tab. No duplicate-to-experiment advice.
- **One agent, one responsibility; one chat window = one agent.** No "add one capability at a time", no "5–10 examples" testing rule — build, test once, let it run, refine from real results.
- Steps component only for real sequences (parallel options → Tabs or tables; non-sequential lists → tables).
- Exact numbers to preserve: $50 vs $0.50/month (~100x) trigger example; PTC 30–80% + 570s/200credits vs 60s/40credits; tiers ~3–4x.

## Images

- Product screenshots live in `images/` (PNG). Simon supplies them via Desktop (Cmd+Shift+4 files — chat-pasted images can NOT be extracted). Annotate highlights (indigo rounded rects via PIL) like versioning-restore-chat.png; crop out irrelevant UI/PII where possible.
- Diagrams are hand-built SVG pairs (`*-light.svg`/`*-dark.svg`) embedded via Frame + `className="block dark:hidden"` pattern. Do NOT inline SVG in MDX (sanitizer strips text/circle). No caption text inside SVGs — use the Frame caption. Connectors: tree/elbow style ending at card edges, never crossing content.
- Genericize customer names in examples (no Sennder/EGYM specifics in rendered content).
- Appearance is forced light (`docs.json` appearance strict); dark-safe CSS + dark SVG variants kept in case dark returns.

## Open items

- One screenshot TODO: the template library (sidebar > Templates or a team space's Templates tab) for the deploy section on share/templates.
