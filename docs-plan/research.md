# Docs restructure: research and plan

Date: 2026-11-30. Source of truth: tahoe `origin/main` @ `9f6eaadc4`.
Status: approved plan (product owner decisions of 2026-11-30). User tab moved in PR 3, Developer tab in PR 5, Admin tab in PR 4. Next: move the docs into tahoe (see the last section).
Inputs: `.context/research/{decisions,user,admin,developer}.md`. Where a research file disagrees with `decisions.md`, this file follows `decisions.md`.

How to use this file: one section per tab. Each page entry is the brief for whoever writes that page. Tahoe paths are relative to `tahoe/code`; shorthand `R/` = `frontend/src/routes/(app)/`, `A/` = `R/agents/$id/`, `AD/` = `R/admin/`.

---

## Decisions

1. **No chapters, no videos.** Drop the chapter model and the Video Series. No "Chapter N" overview pages; groups are plain feature names. Redirect old chapter and video URLs. Remove the "Watch:" video cards from about 10 pages. Update CLAUDE.md (chapter rules, nav description).
2. **Title Case, short titles** for page titles and sidebar labels (noun, or verb + noun). Headings inside pages stay sentence case. Record this in `STYLE_GUIDE.md` and AGENTS.md.
3. **Langdock page template and voice** (details in `STYLE_GUIDE.md`, written separately): one-sentence definition as the frontmatter description; short sections; plan and role limits near the top in a callout; FAQ accordion at the bottom only where real user questions exist. "You" for the reader, "Dataleap" when the product acts, never "we". Product truths (chat-first, cost numbers) stay, stated as plain facts.
4. **"Workspace"** is the Admin tab's umbrella term. The UI entry is **Workspace Settings**. Page names that the UI calls Organization keep that label in click paths (**Organization** page, "Organization spending limit").
5. **Compliance API** is the one name on both Admin and Developer pages (product term: `/v1/compliance`, scope group **Compliance**). "Audit" appears in description text for search only.
6. **Dashboards are an app use case**, not a feature. No dashboards page; "a dashboard is a typical use case for an app".
7. **n8n / Make: one SEO line, no import claim.** "What you used to build in n8n or Make, you can now do in Dataleap": describe it in chat, Dataleap builds it, deterministic where possible.
8. **BYOK wording, option B:** "Use models from your own cloud account instead of Dataleap's. Connect **Google Cloud** (Claude + Gemini in your own Vertex AI project) or any **OpenAI-compatible** endpoint (OpenAI, Azure OpenAI, self-hosted). Amazon Bedrock and Anthropic are named too, with 'contact Dataleap' for setup." Shipped UI: only Google Cloud and OpenAI-compatible on **Model Providers** (Enterprise).
9. **Troubleshooting is one page** with six accordion questions. No error-message catalog. FAQ is trimmed and refreshed. Changed 2026-11-30 (Jan, PR 3 review): Troubleshooting is one shared last group, like Langdock's, holding the Troubleshooting page (sidebar "Common Problems") and the FAQ. Changed again 2026-11-30 (Jan): Common Problems and FAQ are ONE page, `faq.mdx`, with **Common problems** as its first section; the Troubleshooting group holds only the FAQ; `/troubleshooting` redirects to `/faq#common-problems`.
10. **API reference pages are hand-written MDX**, one per endpoint. Frontmatter `api: "GET https://api.dataleap.ai/v1/..."` for sidebar method badges; playground hidden; **no** `openapi.yaml`. A repo skill documents the tahoe sources, the template, a check script (page tables vs. code) and `mint validate`.
11. **PR order:** 1 layout (tabs, anchors, logo, fonts, changelog), 2 this plan, 3 User tab, 4 Admin tab, 5 Developer tab.

Terminology reminders (AGENTS.md, CLAUDE.md): "integration", never "connected app"; "app", never "interface" (except literal API paths and tool names in code format); "account", not "login"; **Team account** / **Personal account**, never "Shared account"; never bare "Teams" for Microsoft Teams.

---

## User tab

### Outline

```
Introduction
├── (no home page: removed 2026-11-30 by Jan; the root redirects to the first page, Dataleap's Philosophy)
├── Dataleap's Philosophy        introduction/philosophy.mdx       ← introduction/what-is-dataleap.mdx + core of build/shape-agent-behavior.mdx
└── Getting Started              introduction/getting-started.mdx  ← introduction/getting-started.mdx
Agents
├── Your First Agent             agents/your-first-agent.mdx       ← build/your-first-agent.mdx + build/shape-agent-behavior.mdx (instructions, HITL)
├── Integrations                 agents/integrations.mdx           ← build/connect-your-tools.mdx + share/connected-accounts.mdx
├── Add Knowledge                agents/add-knowledge.mdx          ← build/add-knowledge.mdx
├── Database                     agents/database.mdx               ← build/agent-database.mdx
├── Skills                       agents/skills.mdx                 ← scale/skills.mdx (+ skills part of share/hand-over-agents.mdx)
├── Triggers                     agents/triggers.mdx               ← build/triggers.mdx
├── Runs                         agents/runs.mdx                   ← build/check-your-runs.mdx
├── Deterministic Workflows      agents/deterministic-workflows.mdx← build/triggers.mdx § Entry command + scale/programmatic-tool-calling.mdx
├── Models and Cost              agents/models-and-cost.mdx        ← scale/sub-agents-and-intelligence-levels.mdx + admin/credits-and-usage.mdx (chat vs run costs, levers)
├── Versioning                   agents/versioning.mdx             ← build/versioning.mdx
├── Agent-to-Agent Communication agents/agent-to-agent.mdx         ← scale/agent-to-agent-communication.mdx
└── Budgets                      agents/budgets.mdx                ← admin/credits-and-usage.mdx (own usage, per-agent limit) + new
Sharing
├── Share an Agent               share/share-an-agent.mdx          ← share/share-an-agent.mdx + share/when-to-share-what.mdx + share/hand-over-agents.mdx
├── Teams                        share/teams.mdx                   ← share/team-spaces.mdx
└── Templates                    share/templates.mdx               ← share/templates.mdx + share/locked-templates.mdx
Apps
├── Build an App                 apps/build-an-app.mdx             ← scale/apps.mdx + scale/dashboards.mdx (as use case)
├── Update an App                apps/update-an-app.mdx            ← scale/apps.mdx § Change it and publish
└── Share an App                 apps/share-an-app.mdx             ← scale/apps.mdx § Share, See who uses it, Can't open
MCP
├── Connect Your AI Client       mcp/connect-your-ai-client.mdx    ← developer/mcp-server.mdx draft (user parts)
└── Use MCP Servers in Agents    mcp/use-mcp-servers.mdx           ← new
Troubleshooting
└── FAQ                          faq.mdx                           ← faq.mdx + Common problems section (+ tables from connect-your-tools, apps)
```

Folder choice: `share/` keeps its URLs (fewest redirects). `build/` and `scale/` are chapter names, so their pages move to `agents/` and `apps/`.
Left out on purpose: flagged features (Memory, Agent map), Leaderboard, Impact tab, Remote Access, Chat mode.

### Dataleap's Philosophy
- **What the product does:** an agent connects integrations, knowledge, instructions and triggers into one job. Users build, refine and fix agents in the agent's chat (chat-first). Capability groups in the **Supported Apps** dialog: **New**, **Workspace**, **Built-in**, **Dataleap**, **Official MCP**, **Partner** (`R/-lib/group-apps.ts`).
- **Built from:** `introduction/what-is-dataleap.mdx` (anatomy, mental model, agent shapes, how it works, vision); "One agent, one responsibility" from `build/shape-agent-behavior.mdx`; "Train it, don't judge it" from `build/your-first-agent.mdx`.
- **Fix:** remove the "Chat interface agent" row ("hosted chat interface is on its way"); apps have shipped. Remove the OCR claim from the built-in tools bullet (no OCR tool in `backend/seeds/integrations/`). Remove the two video cards.
- **Notes:** keep it a principles page; link to Your First Agent for the how-to. No marketing tone.

### Getting Started
- **What the product does:**
  - Onboarding: **Welcome to Dataleap** (**First name**, **Last name**, **Continue**); for workspace creators **Set up your workspace** with **Workspace name** and **Region** (**European Union** / **United States**). Progress: **Initializing your workspace** → **Creating your first agent** → **Almost ready** (`R/onboarding/workspace.tsx`, `R/-components/onboarding-entry-gate.tsx`).
  - Sidebar: **Home**, **Agents**, **Skills**, **Templates**, **Activity**, plus Search, Teams, Recent (`R/-components/app-sidebar.tsx`).
  - **New Agent** with a **Personal** / team picker; `/new` placeholder **Reply to Dataleap**.
  - Agent page: **Workflow** button (sub-tabs **Triggers** / **Instructions** / **Tools**), **App**, **Storage**, **Usage**, **Versions**; **Runs** and **Run** for editors.
  - Settings tabs: **Account**, **Switch Org**, **Usage**, **Integrations**, **MCP** (`R/-components/settings/settings-dialog.tsx`).
- **Built from:** `introduction/getting-started.mdx`.
- **Fix:** Knowledge now lives at **Storage** › **Knowledge**, not a **Knowledge** panel. Add onboarding region and Settings tabs.
- **Notes:** don't mention **Memory**, **Remote Access**, **Leaderboard**, **Impact**.

### Your First Agent
- **What the product does:**
  - Build from **Home** or `/new`. Setup chat starts on **Pro**; Basic is not offered for setup (`A/index.tsx`).
  - **Activate connections** card: **Approve all** / **Approve** (`A/-components/connection/connection-activation.tsx`).
  - Messages queue while the agent works: "Chat is already working"; "{Name}'s message is being worked on. Yours sends next." (`A/-components/queued-behind-other-notice.tsx`).
  - Instructions live at **Workflow** › **Instructions**.
- **Built from:** `build/your-first-agent.mdx` (up to date: build loop, queue) + `build/shape-agent-behavior.mdx` (four parts of instructions, human in the loop).
- **Fix:** add a short tour of the agent page tabs (anchors later pages). Remove video card.
- **Notes:** no "add one capability at a time", no "test on 5–10 examples". Build, test once, let it run, refine from real runs. Don't document the Impact capture card or Agent map.

### Integrations
- **What the product does:**
  - Connect in **Settings** › **Integrations**: **Add Integrations** → **Connect**; tabs **All / Personal / Team**; row menu **Add to team**, **Reconnect**, **Disconnect** ("Turn off all N agents") (`R/-components/settings/connected-apps-section.tsx`). Some integrations offer another auth method ("Use a {method} instead", e.g. Service account; ADR 0153).
  - Per-agent activation: **Activate connections** → **Approve all** / **Approve** / **Continue**; states **Activated** / **Continued** / **Skipped**. **Workflow** › **Tools** lists **Personal** / **Organization** connections, **API calls**, **Files**.
  - Browse: **Supported Apps** dialog from **Connect Integrations** (Home) or **Integrations** (`/new`). Missing one: "Can't find what you're looking for?" → **Request Integration** (**Name**, **How would you use it?**, **Submit**); goes to Dataleap, not the admin.
  - Blocked tool: members **Request** access with a **Reason for access** (`R/-components/apps-dialog/request-tool-access-dialog.tsx`).
  - **Built-in tools:** no account to connect, but still approved in Activate connections (`backend/prompts/system_prompt_chat_agent.go:74-82`). App-side: **Receive Webhooks**, **API Calls**, **Knowledge Base**, **Web Search**. Seeded: Google Search, Google Trends, Google Alerts, Image Generation, Transcription, Contact Intelligence, LinkedIn, YouTube, Podcast Search, Jev (only where enabled). Some cost credits per call; UI cue **Some tools use additional credits** and "Uses {n} credit(s) per call" (`R/-components/apps-dialog/built-in-tools.ts`, `backend/seeds/integrations/*.json`).
  - **Team and Personal accounts** section: **Team account** vs **Personal account**, chosen under **Who can use it?**; owner approves the named tools per agent (ADRs 0149–0151).
- **Built from:** `build/connect-your-tools.mdx` (up to date), `share/connected-accounts.mdx` (up to date, condense into one section).
- **Fix:** built-in tools missing everywhere; Supported Apps, Request Integration and member-side Request access missing. Move "Troubleshoot connection issues" table to Troubleshooting (link back).
- **Notes:** don't list Dataleap Admin Tools on the User tab. Don't preach pruning permissions; Dataleap handles minimal access. Per-call prices: see Open items.

### Add Knowledge
- **What the product does:** **Storage** › **Knowledge**, dropzone + **Browse files** (`A/-components/knowledge/knowledge-dropzone.tsx`). Types: PDF, TXT, DOCX, PPTX, XLSX, MD, CSV, HTML. 50 MB per file. The agent reads it via the built-in **Knowledge Base** tool.
- **Built from:** `build/add-knowledge.mdx`.
- **Fix:** path is **Workflow** button › **Storage** › **Knowledge** (not "side panel › Knowledge"). File list: drop PPT, add XLSX, MD, CSV, HTML.
- **Notes:** skills-vs-knowledge only as a short bottom note.

### Database
- **What the product does:**
  - **Storage** › **Database**. Empty state: "Database keeps the data your agent saves…" + **Ask the agent to store data** (`A/-components/database/database-section.tsx`).
  - Viewer: **Tables**, **Refresh**, **Export** (**Export as CSV** / **Export as Excel**), **Open full view**; full page shows **Read only**.
  - States: "being prepared", "could not be prepared", "could not be loaded".
  - Row access: **Protected** badge, plain-language summary, **Not in effect**, **Policies** hover, "Views app viewers can't use: …" (ADR 0115, `frontend/src/components/database-viewer/database-protection.tsx`). On for every agent.
- **Built from:** `build/agent-database.mdx`.
- **Fix:** **Storage** tab, not **Workflow** › **Database**. Gone labels: **Tables saved by this agent**, **View data**, **No database yet**. Add the Protected / policies display (apps show each viewer only their rows). Keep: export, read only, restore doesn't roll back, copies start empty, archive deletes after 10 days.

### Skills
- **What the product does:** **Skills** sidebar area; sharing **Personal** / **Team** / **Org** (`R/skills/-components/skill-sharing-dialog.tsx`). Create from agent chat or in Skills (**Create in Chat** / **Create Manually** / **Import Skill**). Skill upload limit 30 MB ("File is too large. The maximum is 30 MB.").
- **Built from:** `scale/skills.mdx`; "Hand over your skills" from `share/hand-over-agents.mdx`.
- **Fix:** remove video card; check nothing else stale (research found none).
- **Notes:** ONE definition ("reusable part of an agent") in the description only. Create paths as Tabs. Use = reference the skill explicitly in the agent. Admins can disable org-shared skills (link to Admin › Models, Workspace skills section).

### Triggers
- **What the product does:**
  - **Workflow** › **Triggers**, grouped **Schedules** / **Events** / **Chat** (`A/-components/workflow/triggers-tab.tsx`). Types: schedule (**Scheduled**), integration event (incl. email), **Webhook** (**Copy webhook URL**), Chat/sharing (**Who**: "People and teams with Can use", **Managed in** › **Sharing**).
  - Detail fields **Runs**, **Next run**, **Account**, **When**, **Filter**, **URL**. Top bar **N trigger(s)** / **No triggers**; switch tooltip **Enable this agent** / **Disable this agent** / **Add a trigger to enable this agent**.
  - **Duplicate** copies schedule and webhook triggers; the copy is created turned off (`backend/database/agent_duplicate.go`). **Move to team** can turn an agent off when no trigger is left.
- **Built from:** `build/triggers.mdx` (mostly up to date).
- **Fix:** "a copy starts turned off" (the agent is off, not individual triggers). Drop "Manual" as a trigger type; that's the **Run** button. Move the Entry command section to Deterministic Workflows, leave a one-line link. Remove video card.
- **Notes:** event-based is often best (not "almost always"); be as precise as possible; keep $50 vs $0.50/month (~100x).

### Runs
- **What the product does:**
  - Statuses **Success**, **Degraded**, **Failed**, **Completed**, **Running**, **Idle**, **Stopped** (`frontend/src/components/trace/run-status-icon.tsx`).
  - Run details: **Status:**, **Cost** (hidden at 0), **Triggered at:**, **Messages:**, **Back to runs**, **Newer run** / **Older run**.
  - Outcome correction (Can edit): **Confirm**, **Change**, **Mark as …**, **Edit reason**, **Remove correction** (`A/-components/run/run-outcome-control.tsx`, ADR 0133).
  - **Activity** › **Runs** panel: **Fix error**, **Open agent**, **Open run**. Home: "{agent} failed: {reason}".
- **Built from:** `build/check-your-runs.mdx` (up to date).
- **Fix:** title change only; link Troubleshooting for failed runs.

### Deterministic Workflows
- **What the product does:**
  - Dataleap moves as much of a workflow into code as possible, so those steps have no model cost; the model only handles judgment.
  - **Entry command** (ADR 0146, shipped 2026-11-25, no flag): a script runs before the model on trigger-started or manual runs; if it ends the run, there is no model call and the run is **Success**. Sandbox time is not billed; paid tool calls are. Chat shows **Updating how runs start...** / **Updated how runs start**. No settings UI: ask in chat (`docs/agents/feature-map/entry-command.md`, `backend/runtime/tools/internal_tools/set_entry_command_tool.go`).
  - **PTC** (automatic): scripts do mechanical work inside a model-driven run; 30–80% cheaper, never zero. Keep 570s/200 credits vs 60s/40 credits.
- **Built from:** `build/triggers.mdx` § Skip quiet runs with an Entry command, `scale/programmatic-tool-calling.mdx`, `changelog.mdx` entry.
- **Fix:** new page. Add the "do the whole job in code" angle. One SEO line for n8n / Make (Decision 7).
- **Notes:** never "no cost" in absolute terms; say "no model cost". Pitch: manage agents and deterministic workflows in one place (never "interface"). PTC is automatic; the one user action is asking "Would PTC make sense here?". Don't use the Agent map **AI** / **Script** / **You** labels (flagged).

### Models and Cost
- **What the product does:** presets **Basic** / **Pro** / **Expert** / **Customize** (`frontend/src/components/ai-elements/model-selector.tsx`). Setup on Pro (or Expert); Basic is the run default. Sub-agents are listed under **Workflow** › **Instructions** › **Subagents** (`A/-components/workflow/instructions-tab.tsx:132`).
- **Built from:** `scale/sub-agents-and-intelligence-levels.mdx`; "Chat costs vs. run costs" and "Reduce the spend: the levers that matter" from `admin/credits-and-usage.mdx`.
- **Fix:** sub-agents are under **Instructions** › **Subagents**, not **Tools**; replace `subagents-tools-tab.png`. Remove video card.
- **Notes:** two evidence paths: runs fine → stay on Basic (or lower a raised preset); misses info or times out → Pro, then Expert. Tiers ~3–4x. Sub-agents briefly, as automatic. Admins pick allowed models (link Admin › Models).

### Versioning
- **What the product does:**
  - **Versions** tab: **Current version**, **Past version**, **Setup version**; **Restore to this version** (also inline in chat).
  - Dialog **Restore this version?**: setup and versioned files return; run outputs untouched; "Later messages will be permanently deleted."; database tables unchanged. **Restore version** → **Version restored** (`A/-components/version/restore-agent-dialog.tsx`).
  - "This version's files can't be restored." for old versions. After runs changed things: **Restore the setup version?**, **Restore after run finishes**. Managed (locked-template) agents can't be restored. Apps aren't in Versions.
- **Built from:** `build/versioning.mdx`.
- **Fix:** add restore consequences, database not rolling back, setup-version restore, unrestorable versions, managed agents. Soften "test against the same examples". Remove video card.
- **Notes:** no duplicate-to-experiment advice.

### Agent-to-Agent Communication
- **What the product does:** agents call others via `call_agent` / `search_agent`; trace shows **Calling agent** / **Called agent** (`backend/runtime/tools/internal_tools/call_agent_tool.go`). Apps can call agents too (ADR 0075); a called agent pays for its own run.
- **Built from:** `scale/agent-to-agent-communication.mdx`.
- **Fix:** sub-agents are under **Workflow** › **Instructions** › **Subagents**, not **Tools**. Verify "Who an agent can reach" against `search_agent` scope before keeping it.
- **Notes:** availability for all orgs unconfirmed (Open items). No Agent map.

### Budgets
- **What the product does (member view):**
  - **Personal weekly budget** (Enterprise): user override → team (largest of your teams) → org default (`backend/service/quota_service.go`). Free, Pro, Max: one plan-wide shared workspace budget.
  - Where: **Activity** › **Cost**, Settings › **Usage** ("Budget usage", "Resets {when}"), profile dropdown. Home pill from 80% (`R/-components/quota-warning.tsx`).
  - Over budget: "You've hit your weekly limit" dialog with **Upgrade Plan**; "Not sent. The weekly budget is used up."; email "Agent run skipped: Credit quota exceeded".
  - Who pays: a personal agent bills its owner (incl. others' Can use chats); a team agent bills the team's pooled **Team-agent budget**. Past spend stays with the old payer after a move (ADR 0099).
  - Team budget states ("No team budget yet", "Team budget used up", "Agents can't run"); team admin **Request more budget** / **Withdraw request**; "Every organization admin gets an email and can approve it." No request path for personal budget.
  - Per-agent **Weekly Budget Limit** (default **Unlimited**) in the Activity agents table; banner "Weekly budget almost reached" / "exceeded".
  - Organization spending limit (Enterprise, weekly): pauses runs and chats for everyone (`frontend/src/components/org-spending-limit-notice.tsx`).
  - Agent **Usage** tab: **Total cost**, **Runs cost**, **Chat cost**, **Number of runs**, **Avg cost per run**, **Avg tool cost per run**, **Weekly run budget**.
- **Built from:** `admin/credits-and-usage.mdx` § Your own usage, § Limit what one agent can spend; note in `share/team-spaces.mdx`.
- **Fix:** everything else is new. Stale claim to drop everywhere: "org limits never block".
- **Notes:** plan callout at top (personal budgets are Enterprise). Enterprise member + **Upgrade Plan**: see Open items.

### Share an Agent
- **What the product does:**
  - Roles: **Can use**, **Can edit**, **Can manage**, **Owner** (`frontend/src/lib/agents/agent-role.ts`). **General access** for the owning team: **Can edit** / **Can use** / **Can ask for access**, or **People invited to this agent** (`frontend/src/lib/agents/general-access.ts`).
  - **Make owner**, **Move to team** / **Move to personal**, **Copy link**, **Remove access**, **Access requests**. Can use banner "Can use · You can chat, not edit"; Can use sees only **Workflow** and **App**.
  - "Managed agents cannot be shared".
- **Built from:** `share/share-an-agent.mdx` (up to date, ADRs 0144/0147); when-to-share table from `share/when-to-share-what.mdx`; handing over from `share/hand-over-agents.mdx`.
- **Fix:** merge only; no stale claims found.
- **Notes:** never "whoever created it gets Can manage"; never "Can use sees its files"; never Visible/Hidden; no "No access"; no "sharing by copying".

### Teams
- **What the product does:** team spaces, team admins (the creator is team admin), any member can create a team, **Move to team** / **Move to personal** (turns the agent off if no trigger is left: "Add a trigger, then turn it back on."; `frontend/src/components/agents/move-agent-plan.tsx`). Team agents bill the team budget.
- **Built from:** `share/team-spaces.mdx` (up to date).
- **Fix:** link Budgets for the team budget; link Integrations for Team accounts.
- **Notes:** short and purpose-first; no trigger-copy warning here (canonical on Triggers).

### Templates
- **What the product does:** **Templates** sidebar area; template builder (`A/template/route.tsx`); **Locked Template** type; managed agents can't be shared, duplicated or restored (`frontend/src/components/agents/agent-action-dropdown.tsx`).
- **Built from:** `share/templates.mdx`, `share/locked-templates.mdx` (as a section: updates reach every clone, what stays yours, when to lock).
- **Fix:** merge. Copies and templates don't carry the app.
- **Notes:** open screenshot TODO (template library) stays.

### Build an App
- **What the product does:**
  - **App** tab: "Apps are pages your agent builds and hosts for you." Builders get **Ask the agent to build one** (`A/-components/interface/interface-section.tsx`).
  - Chat: **Creating app...** → **App created**, **Publishing app version...** → **App version published**; preview card **App · v{n}**, **Open preview**, **Open in new tab**.
  - One app per agent. Disabling the agent keeps the app working; archiving stops it (ADR 0072).
  - Buttons that run agents; per-viewer view (app code receives viewer email, kind, name, role; ADR 0102).
- **Built from:** `scale/apps.mdx` (up to date) + `scale/dashboards.mdx` (request examples, buttons).
- **Fix:** replace "App or dashboard?" with "a dashboard is a typical use case for an app".
- **Notes:** never "interface". Don't mention Chat-mode agents. App vs HTML file distinction is not a docs feature (Decision 6). Cost line: see Open items.

### Update an App
- **What the product does:**
  - All changes via the setup chat; no code editor, no Publish button.
  - Live draft while editing; publishing builds **vN**; failed build publishes nothing; after 30 idle minutes the app returns to the last published version (ADR 0086). Labels **Draft · unpublished changes**, **Draft · starting…**, **Draft · has an error**.
  - **Request edits** (desktop, builders; ADR 0101): "Click anything to request an edit", **What should change?**, **Cancel** / **Add** / **Send**; up to 5 requests per message (`A/-components/interface/request-edits-button.tsx`, `A/-components/interface/composer-requests.tsx`).
  - Older versions: ask in chat ("Restore the app to v2"); republished as a new version; database not rolled back.
- **Built from:** `scale/apps.mdx` § Change it and publish new versions.
- **Fix:** add **Request edits** (only in `changelog.mdx` today).

### Share an App
- **What the product does:**
  - **Share** popover; only Can manage edits it (`A/-components/interface/share-interface-popover.tsx`). Role **Can view**. Targets: person, team, **Everyone in {org}**, **Invite {email}** (guest), **Everyone with a @{domain} address**. **Copy link** ("Only people with access can open this link").
  - Guests verify by 6-digit emailed code (10 minutes); browser stays signed in 370 days; domain guests re-verify every 90 days (ADR 0096). Free and disposable domains rejected. No public link.
  - Viewers act with the agent's integrations. Every agent role, incl. Can use, opens the app; app-only access via the app's Share (ADR 0093).
  - **Analytics**: **Last 7 / 30 / 90 days**, **Page views**, **Unique visitors**, **Audience**, **Most viewed pages**.
- **Built from:** `scale/apps.mdx` § Share your app, § See who uses it, § If someone can't open the app (up to date).
- **Fix:** none beyond the split; keep the can't-open table here and link from Troubleshooting.

### Connect Your AI Client
- **What the product does:**
  - **Settings** › **MCP**: "A key acts as you, with your access." **Create key** → **Name**, **Expiration** (**30 days / 90 days / 1 year**); admins also see **Admin scopes** (`R/-components/settings/mcp-section.tsx`, `create-mcp-key-dialog.tsx`).
  - **Connect a client**: tabs **Claude Code** / **JSON config**; URL `https://api.dataleap.ai/v1/mcp`. Status **Active** / **Expired** / **Revoked**, **Never used** / "Last used"; **Revoke**.
  - Every member, every plan. About 120 requests a minute per key.
  - What you can do: chat with your agents, create, enable or archive agents, check runs, list teams.
- **Built from:** `developer/mcp-server.mdx` draft (kept in `docs-plan/drafts/mcp-server.mdx`).
- **Fix:** Cursor setup (Decision 7) is not in the product source; verify the config format first (Open items). Destructive actions preview and need confirmation (also an org-wide tool block).
- **Notes:** OAuth / web connectors (ChatGPT, Claude.ai) not shipped; don't promise them. Link Developer › MCP Server Reference for tools and scopes.

### Use MCP Servers in Agents
- **What the product does:** admins add MCP servers (Enterprise, **Workspace Settings** › **Custom Integrations**). They appear as integrations in **Supported Apps** (**Workspace** group; Dataleap-maintained vendor servers in **Official MCP**). When the admin chose a member mode, members connect with **Connection name** + **Bearer token** and **Test connection** (`R/-components/connection-dialogs/mcp-connection-dialog.tsx`), or sign in with OAuth. Then approve tools as usual.
- **Built from:** new.
- **Notes:** short page; link Admin › Custom Integrations; "ask an admin to add a server".

### Troubleshooting (now the Common problems section of faq.mdx)
- Six accordion questions (Decision 9), each: why it happens, what to do, link.
  1. **My agent failed or gave a wrong result**: **Failed** / **Degraded**, **Fix error** in Activity, correct the status, raise the model tier.
  2. **My agent isn't running**: agent turned off (copy, move to team, no trigger left, turned off by an admin), trigger too narrow, budget reached.
  3. **An integration or tool stopped working**: connection removed or disconnected by an admin ("Agent needs attention"), **Reconnect**, tool restricted by admin → **Request** access.
  4. **I hit a budget limit**: personal, team ("Team budget used up" → **Request more budget**), per-agent, organization limit.
  5. **I can't see or open an agent or app**: role, General access, **Can ask for access**, app Share / guest codes.
  6. **Which files can I upload?**: knowledge types, 50 MB, 10 files per upload, skills 30 MB.
- **Built from:** `build/connect-your-tools.mdx` § Troubleshoot connection issues, `scale/apps.mdx` § If someone can't open the app, `build/check-your-runs.mdx`.
- **Notes:** quote at most one or two UI strings per answer. No Remote Access section (left out).

### FAQ
- **Built from:** `faq.mdx`.
- **Fix:** drop the OCR answer ("Can agents read text from images…"). Rewrite "Can we cap what people spend?" (weekly Organization spending limit does block). Align "I copied an agent" with Triggers (copy starts turned off). Rewrite the two dashboard answers around apps. Repoint `/admin/credits-and-usage` links to Budgets; update all moved links. Remove answers now covered by Troubleshooting.

---

## Developer tab

### Outline

```
Get Started
├── Overview                       developer/overview.mdx                          ← developer/overview.mdx
└── Authentication                 developer/authentication.mdx                    ← developer/api.mdx draft + admin/credits-and-usage.mdx § Export (stale)
Admin API
├── Overview                       developer/admin-api/overview.mdx                ← developer/api.mdx draft
├── Get Cost and Usage             developer/admin-api/get-cost-and-usage.mdx
├── List Agents                    developer/admin-api/list-agents.mdx
├── List Agent Runs                developer/admin-api/list-agent-runs.mdx
├── List Runs                      developer/admin-api/list-runs.mdx
├── List Apps                      developer/admin-api/list-apps.mdx
└── List Integration Activity      developer/admin-api/list-integration-activity.mdx  (Deprecated badge)
Compliance API
├── Overview                       developer/compliance-api/overview.mdx
├── List Activities                developer/compliance-api/list-activities.mdx
├── List Organizations             developer/compliance-api/list-organizations.mdx
├── List Users                     developer/compliance-api/list-users.mdx
├── List Roles                     developer/compliance-api/list-roles.mdx
├── Get Role                       developer/compliance-api/get-role.mdx
├── List Role Permissions          developer/compliance-api/list-role-permissions.mdx
├── List Setup Chats               developer/compliance-api/list-setup-chats.mdx
├── List Setup Chat Messages       developer/compliance-api/list-setup-chat-messages.mdx
├── List Runs                      developer/compliance-api/list-runs.mdx
└── List Run Messages              developer/compliance-api/list-run-messages.mdx
MCP Server
└── Reference                      developer/mcp-server.mdx   (title "MCP Server Reference")  ← developer/mcp-server.mdx draft
```

The drafts `developer/api.mdx` and `developer/mcp-server.mdx` that the research checked are kept, unpublished, in `docs-plan/drafts/` (known errors listed in the Developer briefs below). Two pages are titled "List Runs" (Admin vs. Compliance); their descriptions must say which.

### Conventions (apply to every REST page)
- **Host:** `https://api.dataleap.ai`, one host for EU and US. The key's public ID carries the organization (encrypted); Dataleap routes to the right region (`worker/src/api-key-routing.ts`). Don't document the staging host.
- **Auth:** `Authorization: Bearer <key>`; nothing else accepted; never in a query parameter. Key format `<prefix><public ID>_<secret>`. Prefixes: `dl_admin_` (API key), `dl_mcp_` (MCP key). A key of the wrong kind or malformed → 401 at the edge: `{"title":"Unauthorized","status":401,"reason":"api_key_invalid"}` (or `api_key_required`).
- **Plan:** Enterprise (active or trialing); otherwise `403 plan_not_entitled`.
- **Rate limit:** about 120 requests per minute per key per region, shared across all Admin and Compliance endpoints; `429 rate_limit_exceeded` with `Retry-After` (`backend/api/middleware/admin_api_key_auth.go`). Don't promise a global quota.
- **All endpoints are read-only `GET`.** Responses carry `Cache-Control: no-store`. Every request (allowed or refused) records an `admin_api_key_used` Compliance activity.
- **Error format:** RFC 9457 problem+json plus `reason`: `{ "title", "status", "detail", "reason", "errors"? }`; clients branch on `reason` (`backend/internal/apierror/apierror.go`). Reasons: 400 `invalid_date_range`, `invalid_group_by`, `invalid_filter`, `cursor_invalid`, `unknown_query_parameter` (Compliance); 401 `api_key_required`, `api_key_invalid`, `api_key_expired`, `api_key_revoked`; 403 `insufficient_scope`, `plan_not_entitled`; 404 `not_found` (Compliance); 422 validation (Admin); 429 `rate_limit_exceeded`; 503 `report_data_initializing` (cost-usage); 500 `internal_error`.
- **Pagination (three styles):** Admin API `page_size` + `cursor` → `pagination{page_size,next_cursor}`; Compliance activities `limit` + `after_id`/`before_id` → `has_more`, `first_id`, `last_id`; other Compliance lists `limit` + `page` → `next_page` (directory lists also `has_more`). Cursors are opaque.
- **Dates and money:** Admin reports take `YYYY-MM-DD` in the org's billing timezone, end exclusive; rows carry `bucket_starts_at`/`bucket_ends_at`. Compliance time filters need RFC 3339 with an offset. Timestamps RFC 3339 UTC with milliseconds. Money is a 6-decimal string with `currency`; `dataleap_tokens` 4 decimals; impact `money` integer cents.
- **IDs:** `<prefix>_<20 chars>`: `a_` agent, `r_` run, `u_` user, `team_`, `org_`, `ifc_` app, `b_` message, `aae_` tool-call event, `cact_` other activity, `ak_` API key, `mk_` MCP key, `conn_` connection. snake_case fields; pass unknown fields and types through.
- **Page template (Decision 10, Langdock-style since 2026-11-30):** Title + one-line description; intro paragraph; **Before you start** (scope, Enterprise); **Base URL**; **Request format** (Parameter / Type / Required / Description table); **Examples** (a `<CodeGroup>` with cURL, Python `requests`, and JavaScript `fetch`); **Response format** (field table, then **Example response** JSON); **Error handling** (status, reason, fix). The Developer overview follows Langdock's API introduction: Available APIs with a link per endpoint, then Getting started (Base URL, Authentication, Rate limits, Errors). Frontmatter `api: "GET https://api.dataleap.ai/v1/..."`; playground hidden in `docs.json`.
- **Sources for each page:** request structs in `backend/api/admin_*.go` (Huma `query`/`doc` tags) and `Parse*Request` in `backend/service/compliance_*_service.go`; response types listed per page; prose and examples from `docs/guides/admin-*-api.md` and `docs/guides/compliance-api.md` (current). Don't use `R/admin/api-keys/-lib/agent-instructions.ts` as a schema source (stale).

### Endpoint inventory

| Method | Path | Page title | Scope |
|---|---|---|---|
| GET | `/v1/admin/cost-usage` | Get Cost and Usage | `cost_usage:read` |
| GET | `/v1/admin/agents` | List Agents | `agents:read` |
| GET | `/v1/admin/agent-runs` | List Agent Runs | `agents:read` |
| GET | `/v1/admin/runs` | List Runs (Admin API) | `agents:read` |
| GET | `/v1/admin/interfaces` | List Apps | `agents:read` |
| GET | `/v1/admin/app-activity` | List Integration Activity (Deprecated) | `app_activity:read` |
| GET | `/v1/compliance/activities` | List Activities | `compliance_activities:read` |
| GET | `/v1/compliance/organizations` | List Organizations | `compliance_org_data:read` |
| GET | `/v1/compliance/organizations/{org_id}/users` | List Users | `compliance_org_data:read` |
| GET | `/v1/compliance/organizations/{org_id}/roles` | List Roles | `compliance_org_data:read` |
| GET | `/v1/compliance/organizations/{org_id}/roles/{role_id}` | Get Role | `compliance_org_data:read` |
| GET | `/v1/compliance/organizations/{org_id}/roles/{role_id}/permissions` | List Role Permissions | `compliance_org_data:read` |
| GET | `/v1/compliance/apps/sessions` | List Setup Chats | `compliance_user_data:read` |
| GET | `/v1/compliance/apps/sessions/{session_id}/messages` | List Setup Chat Messages | `compliance_user_data:read` |
| GET | `/v1/compliance/apps/runs` | List Runs (Compliance API) | `compliance_user_data:read` |
| GET | `/v1/compliance/apps/runs/{run_id}/messages` | List Run Messages | `compliance_user_data:read` |

Not public, leave out: `/api/admin/agents/{id}/turn-off|turn-on`, `/api/admin/api-keys`, `/api/mcp-keys`, `/api/health`.

### Overview
- **What it covers:** two ways in: MCP server (personal MCP key, acts as you, every plan) and the API (API key, acts as the organization within scopes, Enterprise, read-only).
- **Built from:** `developer/overview.mdx` (current).
- **Fix:** add that MCP admin scopes for Agents, Budgets and Agent controls are Enterprise-only. Link Authentication and MCP Server Reference.

### Authentication
- **What the product does:**
  - **Workspace Settings** › **API Keys** (Enterprise; Owner, Admin, Security reviewer, or custom role with API keys: Manage).
  - Scopes are a per-resource **None** / **Read** control, grouped: **Usage** (**Cost and usage** `cost_usage:read`, **Agents** `agents:read`), **Compliance** (**Activities** `compliance_activities:read`, **Members and roles** `compliance_org_data:read`, **Chats and Runs** `compliance_user_data:read`), **Legacy** (**Integration activity** `app_activity:read`, "Being replaced by Compliance activities") (`R/admin/api-keys/-lib/scopes.ts`).
  - Scope ceiling: you can only grant scopes for data you can read ("Your role can't grant this access"). An Admin can't grant activity or content scopes; a Security reviewer can't grant `cost_usage:read` (`backend/service/admin_api_key_service.go`).
  - Expiry **Never** (default), **30 days**, **90 days**, **1 year**, **Custom** (ends at end of day, org timezone). Token shown once. Key belongs to the org, survives its creator. Revoking is irreversible.
  - Plus: host, header, key prefixes, rate limit, error format (Conventions).
- **Built from:** `developer/api.mdx` draft; replaces `admin/credits-and-usage.mdx` § Export cost and usage.
- **Fix (vs. draft):** rate limit per region, not global; full error table with `reason`; don't send readers to **Copy agent instructions** for the schema (stale); "Agents" scope wording from `scopes.ts` ("purpose, owner, status, triggers, apps, and daily run counts"); mention `dl_admin_` and edge 401.

### Admin API Overview
- **What it covers:** the five reports and what each answers, Admin pagination (`page_size` 1–1000, default 100, `cursor`), date rules, money and ID formats, link to errors on Authentication.
- **Built from:** `developer/api.mdx` draft.
- **Fix:** scope "dates are `YYYY-MM-DD`" to the Admin API; note that the deprecated Integration Activity endpoint is listed last.

### Get Cost and Usage
- Daily cost and token usage with full-range totals. Required `starting_date`, `ending_date` (at most 31 days, end exclusive, no later than tomorrow); `group_by` (user|team, agent, model, usage_type; 24 combinations). 503 `report_data_initializing` possible.
- Sources: `backend/api/admin_cost_usage.go`, `service.CostUsageReport` (`backend/service/cost_usage_report_service.go:57`), `docs/guides/admin-cost-usage-api.md`.

### List Agents
- One row per agent, current state (no date window). Filters `query`, `status`, `owner_type`, `inactive_since`, `changed_since`, `agent_id`, `include=tools`, `source_agent_id`, `template`, `origin_type`, `uses` (`interface`, `database`). Fields include `changed_at`, `changed_by`, `last_run_outcome`, `interfaces`, `database`.
- Sources: `backend/api/admin_agents.go`, `service.AdminAgentsPage` (`admin_agents_service.go:75`), `docs/guides/admin-agents-api.md`.

### List Agent Runs
- Daily run counts per agent by outcome, plus `realized_impact` and `currency`. `starting_date`, `ending_date`, `group_by=trigger_type`.
- Sources: `backend/api/admin_runs.go`, `service.AdminAgentRunsReport` (`admin_agent_runs_service.go:52`), `docs/guides/admin-agent-runs-api.md`.

### List Runs (Admin API)
- One row per run, newest first, never content. `starting_date`, `ending_date`, `agent_id`, `kind`, `outcome`, `status`.
- Sources: `backend/api/admin_runs.go`, `analytics.RunsPage` (`backend/region/service/analytics/runs.go`), `docs/guides/admin-runs-api.md`.

### List Apps
- One row per app with grants and usage. `status`, `agent_id`, `usage_days` (7/30/90, default 30). Fields include `viewer_role`.
- Prose says "app"; one sentence: "In the API, apps are called interfaces." Literal path, params and `ifc_` IDs in code format.
- Sources: `backend/api/admin_interfaces.go`, `analytics.InterfacesPage`, `docs/guides/admin-interfaces-api.md`.

### List Integration Activity (Deprecated)
- Short page with a **Deprecated** badge, last in Admin API. Tool-call metadata for a SIEM; `recorded_after`/`recorded_before` (RFC 3339, at most 31 days) + `page_size` + `cursor`. Still live and grantable under **Legacy**. Point to List Activities; no removal date (none in code).
- Sources: `backend/api/admin_app_activity.go`, `docs/guides/admin-app-activity-api.md`.

### Compliance API Overview
- **What it covers:** what the Compliance API is (audit trail of admin, security and tool-call events; members and roles; chats and runs content), the three scopes and who can grant them, cursor polling with `after_id` and `order=asc`, activities appear about 30 s after they happen, kept 1 year, delivered at least once (dedupe by `id`). Unknown query parameters → `400 unknown_query_parameter`; arrays as repeated `name[]=`; RFC 3339 with offset; foreign `org_id` → `404`. Activity-type table by family from `docs/guides/compliance-api.md` § Activity types ("pass unknown types through"). Confidential agents mask conversation content (ADR 0125). One-line deprecation note pointing away from `/v1/admin/app-activity`.
- **Built from:** `developer/api.mdx` draft § Compliance API.
- **Notes:** "audit" in the description for search; title stays Compliance API.

### List Activities
- One feed, 52 types. `limit` (1–1000, default 100), `after_id`/`before_id`, `order` (default desc), `activity_types[]`, `exclude_activity_types[]`, `actor_ids[]`, `created_at.gte|gt|lte|lt`. Response `data`, `has_more`, `first_id`, `last_id`. Show two example items (`app_tool_called`, `admin_api_key_used`); base fields `id`, `type`, `created_at`, `organization_id`, `actor`.
- Sources: `backend/api/compliance.go`, `ComplianceActivityPage` (`compliance_activity_service.go:73`).

### Members and roles pages (List Organizations, List Users, List Roles, Get Role, List Role Permissions)
- Organizations: the key's own org. Users: active members with role IDs. Roles: predefined and custom (predefined IDs are slugs like `security-reviewer`). Get Role: one role, no envelope, no pagination. Role Permissions: one row per admin area (`action`, `resource_type`, `resource_id`).
- Pagination `limit` (1–1000, default 500) + `page` → `data`, `has_more`, `next_page`.
- Sources: `backend/api/compliance_directory.go`, `ComplianceDirectoryPage` (`compliance_directory_service.go:66`).

### Chats and runs pages (List Setup Chats, List Setup Chat Messages, List Runs, List Run Messages)
- Setup chats: one per agent, newest first. Runs: every kind, newest first. Lists: `limit` (1–500, default 100) + `page` → `data`, `next_page` (no `has_more`); filters `created_at.*`, `updated_at.gte`, `agent_ids[]`, `user_ids[]`.
- Messages: `limit` (1–1000) + `page` + `order` → `session`, `data`, `next_page`; `created_at.gte`, `tool_use_input_max_bytes`, `tool_result_max_bytes` (default 10,000 bytes; `-1` = 1 MiB max).
- Sources: `backend/api/compliance_content.go`, `compliance_content_service.go:63-109`.

### MCP Server Reference
- **What it covers:**
  - Endpoint `https://api.dataleap.ai/v1/mcp`: stateless MCP over Streamable HTTP, JSON responses, one POST; server name `dataleap` (`backend/api/mcp_server.go`).
  - Auth `Authorization: Bearer dl_mcp_…`; key acts as its member, re-checked every call; removed member → `401 membership_not_found`; 401 carries `WWW-Authenticate: Bearer realm="dataleap-mcp"`. No OAuth discovery yet.
  - About 120 requests per minute per key. MCP key expiry 30 / 90 (default) / 365 days, no "never".
  - Client config: Claude Code (`claude mcp add --transport http dataleap <url> --header "Authorization: Bearer <key>"`) and JSON config.
  - **8 admin scopes**, each starting at None and offered only if your role allows: `members:read`; `teams:read` / `teams:write`; `agents:read`; `budgets:read` / `budgets:write`; `agent_controls:read` / `agent_controls:write`. A key with no scopes can do what a Member can. Agents, Budgets, Agent controls are Enterprise-only (`backend/region/service/mcpkey/scope.go`).
  - Audit: every call records `mcp_tool_called` (never message text); `mcp_key_created` / `mcp_key_revoked`.
  - "Your client lists only the tools your key and role allow."
- **Built from:** `developer/mcp-server.mdx` draft; `docs/guides/mcp-server.md` (canonical tool table).
- **Fix (vs. draft):** add the tool table; Agent controls Read = "Tool policies and access requests"; rate limit per region; confirmation also applies to an organization-wide tool block. Cursor paths only after verification (Open items).

**27 tools, grouped** (`backend/api/mcp_tools_*.go`):

| Group | Tools | Needs |
|---|---|---|
| Reports | `dataleap_admin_list_agents`, `dataleap_admin_list_runs`, `dataleap_admin_get_agent_runs`, `dataleap_admin_list_interfaces` (apps) | Member; org-wide needs `agents:read` |
| | `dataleap_admin_get_cost_usage` | Member; org-wide needs `budgets:read` |
| Agents and chats | `get_session`, `chat_with_agent` (waits about 50 s), `create_agent` | Can use / Can edit / Member |
| | `set_agent_enabled` | Can edit, or `agent_controls:write` (preview + `confirmed: true` for others' agents) |
| | `archive_agent` | Can manage (preview, then confirm) |
| Teams and members | `list_teams`, `list_team_members`, `add_team_member`, `remove_team_member` (confirm) | Team member / team admin, or `teams:read` / `teams:write` |
| | `list_members` | `members:read` |
| Budgets | `get_budget_overview`, `list_team_budgets`, `list_member_budgets`, `list_budget_requests` | `budgets:read` |
| | `set_team_budget`, `set_member_budget`, `decide_budget_request` | `budgets:write` |
| Tool permissions | `list_integrations`, `list_tool_policies`, `list_tool_access_requests` | `agent_controls:read` |
| | `set_tool_policy` (org-wide block previews first), `decide_tool_access_request` | `agent_controls:write` |

---

## Admin tab

### Outline

```
Workspace
├── Workspace Settings             admin/workspace-settings.mdx        ← admin/overview.mdx (plan table) + admin/users-and-roles.mdx § Organization defaults
├── Users                          admin/users.mdx                     ← admin/users-and-roles.mdx § Members & roles, pending invites
├── Groups & SCIM                  admin/groups-and-scim.mdx           ← new
├── Teams                          admin/teams.mdx                     ← admin/users-and-roles.mdx § Teams
└── Roles                          admin/roles.mdx                     ← admin/users-and-roles.mdx § Organization roles, Custom roles
Integrations
├── Permissions for Integrations   admin/integration-permissions.mdx   ← admin/connected-apps-management.mdx § Integrations & Permissions
├── Tool Requests                  admin/tool-requests.mdx             ← admin/connected-apps-management.mdx § Tool Requests
├── Custom Integrations            admin/custom-integrations.mdx       ← admin/connected-apps-management.mdx § Custom integrations
└── Slack & Microsoft Teams        admin/slack-and-microsoft-teams.mdx ← admin/slack-apps.mdx + new
Manage Agents
└── Manage Agents                  admin/manage-agents.mdx             ← admin/credits-and-usage.mdx § Analytics (part) + new
Usage & Billing
├── Budgets                        admin/budgets.mdx                   ← admin/credits-and-usage.mdx § Budgets (admin)
├── Analytics                      admin/analytics.mdx                 ← admin/credits-and-usage.mdx § Analytics (admin)
└── Billing                        admin/billing.mdx                   ← new
Models
├── Models                         admin/models.mdx                    ← admin/models.mdx (+ Workspace skills section)
└── Bring Your Own Keys            admin/bring-your-own-keys.mdx       ← new
Security & Governance
├── Governance Prompt              admin/governance-prompt.mdx         ← admin/users-and-roles.mdx § Organization defaults (prompt)
├── Compliance API                 admin/compliance-api.mdx            ← admin/credits-and-usage.mdx § Export (stale), connected-apps-management.mdx § Integration Activity (SIEM part)
└── Integration Activity           admin/integration-activity.mdx      ← admin/connected-apps-management.mdx § Integration Activity + new (confidential agents)
```

API Keys are canonical in Developer › Authentication; Admin pages link there. The admin Skills page is a section on Models (same sidebar section, **Models & Skills**), not a page.

Shared facts for every Admin page:
- Click paths start at **Workspace Settings** (profile menu) → `/admin`, which opens the first page you can open; view-only pages open read-only. Never "**Admin** > …" and never "**Controls**" (that section doesn't exist).
- Shipped sidebar sections: **Management**, **Usage & Billing**, **Models & Skills**, **Integrations**, **Chat Apps** (`AD/-lib/admin-nav.ts`). Docs groups don't mirror them; give the real section in each click path.
- Gating: `backend/service/authz/capabilities.go` (Enterprise vs. team plans Pro/Max/Enterprise), roles in `backend/internal/identity/permission.go`. Built-in roles **Owner**, **Admin**, **Finance admin**, **Security reviewer**, **Member**; off Enterprise only Admin and Member (ADR 0105).
- Put the plan and role callout at the top of each page.

### Workspace Settings
- **What the product does:** entry **Workspace Settings**; **Organization** page (**Management**) with **Workspace defaults**: **Currency**, **Timezone** ("Used for organization analytics and team runs."), **Region** ("Where this workspace stores its data.") (`AD/organization/index.tsx`). Plan table: what each plan includes.
- **Built from:** `admin/overview.mdx` (plan table, fine), `admin/users-and-roles.mdx` § Organization defaults.
- **Fix:** add Region; add a Groups row to the plan table; drop "Chapter 5" title.
- **Notes:** Enterprise; Owner/Admin manage, Security reviewer views, custom role **Settings**. System prompt → Governance Prompt; Directory → Groups & SCIM.

### Users
- **What the product does:** **Members** page ("Manage members, pending requests, and invites"): members, access requests, pending invites; **Invite Members**; columns **User**, **Role**, **Can create confidential agents** (Enterprise), **Team admin**, **Actions** (**Remove member**). Multi-role picker on Enterprise; Owner can't combine; custom roles under **Custom**. Sidebar badge "N to decide" for access requests. Profile menu shortcut **Members** (`AD/members/index.tsx`, `AD/members/-components/members-table.tsx`).
- **Built from:** `admin/users-and-roles.mdx` § Members & roles, § Follow up on a pending invite (mostly current).
- **Fix:** add access requests, the confidential column (link Integration Activity), and that manual invites are refused while a directory manages members (ADR 0139).
- **Notes:** title "Users", click path **Members**. Team plans (Pro, Max, Enterprise); Owner/Admin manage, Security reviewer views.

### Groups & SCIM
- **What the product does:** **Groups** page: "Give roles to sets of members", **New group** (`AD/groups/index.tsx`). Directory sync: **Organization** › **Directory**: **Sync now**, **Disconnect the directory**, review step before removals (`AD/organization/directory/index.tsx`). While a directory manages members, manual invites are refused. ADRs 0137–0139.
- **Built from:** new (only one row in the custom-role area table today).
- **Notes:** Enterprise and still behind the `groups` org flag; included by product-owner override. Owner manages; Admin and Security reviewer view. Add a rollout callout (Open items). Writer must read the ADRs and routes; research has few UI labels.

### Teams
- **What the product does:** **Teams** list; team page tabs **Members**, **Connected Integrations**, **Budget**, **Agents** (`AD/teams/$teamId/index.tsx`). Finance admin reaches the team page via budgets.
- **Built from:** `admin/users-and-roles.mdx` § Teams.
- **Fix:** stale "you only see [a team's agents] once you're in the team": admins see every team agent in the **Agents** tab (details on Manage Agents).
- **Notes:** team plans; Owner/Admin manage. Link User › Teams for the member side.

### Roles
- **What the product does:** **Roles** page ("Who can manage what in your organization"): matrix of roles × areas, **New role**, row menu **Duplicate** / **Edit** / **Delete role**, save/discard bar (`AD/roles/-components/roles-page.tsx`). Areas: Roles, Groups and directory, Teams, Billing, Budgets, Usage, **Agent controls**, **Integrations**, API keys, App Activity, Settings (`AD/roles/-lib/role-areas.ts`). Built-in matrix (Owner everything; Admin all but App Activity, Groups view only, roles; Finance admin billing + budgets; Security reviewer views + manages API keys).
- **Built from:** `admin/users-and-roles.mdx` § Organization roles, § Custom roles (current).
- **Notes:** Enterprise; only Owners see the page. Link Groups & SCIM (groups grant roles). The area label "App Activity" is a UI label; prose says Integration Activity.

### Permissions for Integrations
- **What the product does:** **Integrations & Permissions** (**Integrations** section): lists **Restricted** (or **Allowed** when block-by-default is on) and **All Integrations**; per integration **Read-only tools** / **Write/delete tools** with **Allowed to:** (**Everyone** / **No Access** / **Restrict to specific groups:**); per tool **Allow** / **Restrict**; **Team overrides** / **User overrides**. **Integration access settings**: **Block all integrations by default**, **Make blocked integrations invisible to users**, impact preview, **Save changes** (`AD/permissions/index.tsx`). Custom MCP servers, APIs and custom Slack apps appear as integrations; built-in tools too.
- **Built from:** `admin/connected-apps-management.mdx` § Integrations & Permissions (largely current).
- **Fix:** section is **Integrations**, not **Controls**. Keep "what blocking a tool does to agents".
- **Notes:** Enterprise; Owner/Admin manage, Security reviewer views, custom **Agent controls**.

### Tool Requests
- **What the product does:** filters **All**, **Open**, **Accepted**, **Rejected**, **Stale**; columns **User**, **Tool**, **Status**, **Time**, reason. **Approve** → **Approve for**: "{user} only" (user override), "{team} team only" (team override), **Everyone in organization** (removes the restriction) (`AD/permissions/tool-requests/-components/approve-dialog.tsx`). Badge "N to decide".
- **Built from:** `admin/connected-apps-management.mdx` § Tool Requests (current).
- **Fix:** document the **Approve for** choice.
- **Notes:** same gate as Permissions for Integrations.

### Custom Integrations
- **What the product does:**
  - **MCP servers** ("Remote MCP servers that give agents their tools."), **Add MCP server**; columns **Server Name**, **Status**, **Connections**, **Last synced**. Credentials: **OAuth (automatic)**, **Members sign in with OAuth**, **Members provide Bearer token**, **Workspace provides Bearer token**. Presets for Snowflake, NetSuite, Front. **Connection headers** with **Value source** (**Fixed value**, **Member input**, **User email**). **Fetch Tools** → **Import Tools**; **Mutation mode** per tool (`AD/mcp/-components/add-mcp-server-dialog.tsx`).
  - Resync (ADR 0114): new/changed tools apply daily, reach nobody until granted; removed tools hidden ("No longer listed, hidden from agents"); **Review updates**; **Preview resync** → **Apply resync** deletes removed tools. Setup fields locked while connections exist.
  - **APIs** (OpenAPI → tools), wizard Spec → Connection → Tools → Review.
- **Built from:** `admin/connected-apps-management.mdx` § Custom integrations (APIs good; MCP one sentence).
- **Fix:** all MCP server detail above is missing.
- **Notes:** Enterprise; Owner/Admin manage, Security reviewer views, custom **Integrations**. Link User › Use MCP Servers in Agents.

### Slack & Microsoft Teams
- **What the product does:**
  - **Slack** (**Chat Apps**): **Workspace app** card, **Configure scopes & install** / **Install Slack**, **Edit scopes**; **Add custom app** wizard; per custom app **Access and triggers**: **Restrict bot access to private channels**, **Block access to externally shared channels**, **Block triggers in DMs and group DMs**, **Limit triggers to selected channels** (`AD/slack/-components/slack-custom-app-restrictions.tsx`).
  - **Microsoft Teams**: **Link Microsoft 365** (needs a Global Administrator or Cloud Application Administrator); **Open Teams Store** or **Download app package** for the Teams admin center; "Dataleap only reads messages in teams and chats where someone adds the app."; **Where Dataleap is installed**; **Unlink Microsoft 365** (`AD/microsoft-teams/index.tsx`).
- **Built from:** `admin/slack-apps.mdx` (good, recent).
- **Fix:** add the three newer Slack restrictions; click path **Workspace Settings** › **Slack**, not **Admin** > **Slack**; Microsoft Teams is new.
- **Notes:** team plans; Owner/Admin manage. Never bare "Teams".

### Manage Agents
- **What the product does (UI parts only):**
  - **Analytics** agent list: row actions **Turn off** / **Turn on** with **Undo** toast (`AD/analytics/-components/agent-row-actions.tsx`). Enterprise; Owner, Admin, custom **Agent controls: Manage**; you also need to reach Analytics.
  - **Teams** › team › **Agents** tab: every team agent with owner, **Enabled** / **Disabled**, **Hidden**, **Weekly budget usage**, **Spend this week**, **Who can use it**; search, sort (**Newest**, **Closest to limit**), **No owner** filter; **Change owner** / **Choose owner** → **Make owner** without any grant on the agent (ADR 0144; `AD/teams/-components/change-owner-dialog.tsx`). Team plans, so Pro/Max Admins too.
  - When a member is removed, their team agents have no owner and the managers get an email.
- **Built from:** `admin/credits-and-usage.mdx` § Analytics (partial); `admin/connected-apps-management.mdx` (passing mention of **Turn on**).
- **Notes:** not shipped, don't imply: deleting or archiving someone's agent, transferring a personal agent, opening an agent's chat as admin. Indirect effects (tool block, disabled model) link to their pages.

### Budgets
- **What the product does:** **Budgets** tabs **Overview**, **Organization limit**, **Weekly Member Budgets** (default / team / user), **Weekly Team Agent Budgets** (**Standard weekly budget**, per team), **Budget requests**. **Organization spending limit** per week (emails at 80% and 100%, **Stop all spend**); **New teams** "Start on the standard budget"; **Approve small requests automatically** (ADR 0085). Settings dialog **Subscription budgets** (**Token budget**, **Dataleap budget**, **Display currency**) (`AD/budgets/-components/org-spending-limit-section.tsx`). Member budget resolution: user → team (largest) → org default.
- **Built from:** `admin/credits-and-usage.mdx` § Budgets (admin) (stale).
- **Fix:** drop "monthly org budgets are monitoring views / don't block"; add the org limit, requests, auto-approve, new-teams policy, Standard weekly budget. Retake July screenshots.
- **Notes:** Enterprise; Owner, Admin, Finance admin. Link User › Budgets for what members see.

### Analytics
- **What the product does:** tabs **Agents** / **Users** / **Teams**; columns Status (**Active** / **Inactive**), **Setup Cost**, **Run Cost**, **Chat Cost**, **Tool Cost**, **Total Cost**, **Avg Run Cost**, **Impact**, **Connections**; AI summary; **Download** (**CSV file (.csv)** / **Excel workbook (.xlsx)**) (`AD/analytics/-components/details-section.tsx`). Analytics manage can edit others' Impact estimates.
- **Built from:** `admin/credits-and-usage.mdx` § Analytics (admin).
- **Fix:** add tabs, columns, download; link Manage Agents for **Turn off**. Retake July screenshots.
- **Notes:** Enterprise; Analytics view or Budgets view. Impact appears only as a column; the user Impact tab isn't documented.

### Billing
- **What the product does:** **Billing** page: "Usage and contract details for the current billing period" (`AD/billing/index.tsx`).
- **Built from:** new (only the plan table mentions it).
- **Notes:** Enterprise; Owner, Admin, Finance admin. Keep short; writer checks the route for labels (research has few).

### Models
- **What the product does:** presets, **Model Access**, model retirement flow, what members see; **Cost simulator** via **Simulate cost differences** (`AD/models/simulate`, needs Budgets view + Models view). With model providers: "Runs on your providers:" chips and "Runs on {name}, your organization's own provider." (`AD/models/index.tsx`). Workspace skills section: **Skills** page ("Control which skills shared with everyone can be used across the workspace"), per skill **Enable** / **Disable** (**Workspace access**).
- **Built from:** `admin/models.mdx` (good).
- **Fix:** "under **Controls**" → **Models & Skills**. Add Cost simulator and the Workspace skills section (Skills: Enterprise, `org:integrations:*`).
- **Notes:** Models on all plans. No team-level model policy exists.

### Bring Your Own Keys
- **What the product does:** **Model Providers** (**Models & Skills**): "Run catalog models on your organization's own provider accounts. Your provider bills that usage, and requests never fall back to Dataleap's accounts." **Add provider** → **Provider** → **Connection** → **Models**; **Test and save**.
  - **Google Cloud**: Claude and Gemini in your Vertex AI project; **Service account key** or **Workload identity federation**; **Google Cloud project ID**, **Location** (ADRs 0066, 0090).
  - **OpenAI-compatible**: **Base URL**, **API key**, **Protocol** detected; map models to **Name on your server**; data-region warning under **Where data is processed**; https and public hostnames only (ADR 0089).
  - Up to 10 providers; each model served by at most one; unserved models run on Dataleap. Routing table **Answering** / **Failing**; no fallback; sidebar flags "A model provider is failing" (`AD/model-providers/-components/model-provider-registry.ts`, `model-routing-table.tsx`).
- **Built from:** new.
- **Notes:** use Decision 8 wording verbatim in intent; Bedrock and Anthropic "contact Dataleap". Enterprise; Owner/Admin manage, Security reviewer views. Mention that Dataleap-token and tool charges still apply (ADR 0066). Servable models: see Open items.

### Governance Prompt
- **What the product does:** **Organization** › **System prompt**: "Applied to every agent in the organization."; up to 12,000 characters. **History** → **System prompt history** (**All versions**, **Changes** / **Full text**, **Restore**); restore loads into the editor ("Restoring {name}'s version from {date}") and applies only on save; save conflicts detected (`AD/organization/-components/system-prompt-history.tsx`).
- **Built from:** `admin/users-and-roles.mdx` § Organization defaults.
- **Fix:** add History / Restore.
- **Notes:** Enterprise; Owner/Admin manage. There is exactly one org-wide prompt; no team-level prompts.

### Compliance API
- **What the product does:** read-only API for audit and compliance: **Activities** (admin, security and tool-call events), **Members and roles**, **Chats and Runs**; each its own scope in the **Compliance** group of **API Keys**. Activities kept one year. Confidential agents mask conversation content (ADR 0125). Activities scope and Chats and Runs scope need Integration Activity view (Owner, Security reviewer); Members and roles needs Members view.
- **Built from:** `admin/credits-and-usage.mdx` § Export cost and usage (stale: "under **Controls**", "tick", 2 of 6 scopes, legacy scope as SIEM path); `admin/connected-apps-management.mdx` § Integration Activity SIEM paragraph (points at legacy scope).
- **Fix:** delete the duplicate key-creation steps; link Developer › Authentication and Compliance API Overview. SIEMs use Compliance activities, not **Integration activity** (Legacy).
- **Notes:** title "Compliance API"; "audit" in the description.

### Integration Activity
- **What the product does:** **Integration Activity** ("Tool activity across the workspace"): **Time range** (24h / 7d / 30d / 90d / **Custom range**), **All integrations**, **All statuses**, **All users**; detail sheet with input and **Output**; **Download CSV** (`AD/activity/index.tsx`). Tool-call files expire after 7 days (ADR 0124).
  - Confidential agents: Owner grants **Can create confidential agents** on **Members**; the agent shows **Confidential** / **Not confidential** with **Remove confidentiality**; tool input and output show "Tool input and output are hidden for this activity." (`A/-components/confidential-activity-control.tsx`).
- **Built from:** `admin/connected-apps-management.mdx` § Integration Activity.
- **Fix:** add **Download CSV**, confidential agents (missing everywhere).
- **Notes:** Enterprise; Owner and Security reviewer only (Admin can't open it). CSV export is slated for removal (ADR 0125); document briefly until removed.

---

## Next: move the docs into tahoe (decided 2026-11-30, Jan)

After PR 4 (Admin tab) and PR 5 (Developer tab) are merged here, the docs move into the tahoe repo.

- **Folder:** `public-docs/` in tahoe (tahoe's own `docs/` stays for ADRs, guides, and runbooks).
- **Publishing:** Mintlify deploys from tahoe `main` (monorepo path `public-docs`), so docs go live when `staging` is promoted to `main`, together with the features they describe.
- **How:** land or close the open PRs in `mintlify-docs` first; `git subtree add --prefix=public-docs` with full history in one PR to tahoe `staging`; move the `changelog`, `docs-pr`, and `docs-loop` skills into tahoe's `.agents/skills`; add a `docs-ci` workflow (`mint validate` + `mint broken-links` on PRs touching `public-docs/**`); commits follow tahoe's commitlint (`docs: ...`).
- **Jan does in the Mintlify dashboard:** install the Mintlify GitHub App on `dataleap-labs/tahoe`, switch the repository to tahoe, branch `main`, monorepo path `public-docs`. Domain and URLs stay the same.
- **Separately:** the docs bot (`dataleaplabs-team`) is repointed by Jan. Archive `mintlify-docs` with a README pointing to tahoe.

---

## Redirects

Retarget the existing `docs.json` redirects too, so none chain: `/create-your-first-agent` → `/agents/your-first-agent`, `/shape-agent-behavior` → `/agents/your-first-agent`, `/connect-apps` → `/agents/integrations`, `/add-knowledge` → `/agents/add-knowledge`, `/usage-and-runs` → `/agents/budgets`; `/getting-started`, `/use-templates`, `/share/use-only` keep their targets. Delete the stub `share/use-only.mdx`.

| Old URL | New URL |
|---|---|
| `/introduction/overview` | `/introduction/philosophy` |
| `/introduction/what-is-dataleap` | `/introduction/philosophy` |
| `/introduction/getting-started` | unchanged |
| `/build/overview` | `/agents/your-first-agent` |
| `/build/your-first-agent` | `/agents/your-first-agent` |
| `/build/shape-agent-behavior` | `/agents/your-first-agent` |
| `/build/connect-your-tools` | `/agents/integrations` |
| `/build/add-knowledge` | `/agents/add-knowledge` |
| `/build/agent-database` | `/agents/database` |
| `/build/triggers` | `/agents/triggers` |
| `/build/check-your-runs` | `/agents/runs` |
| `/build/versioning` | `/agents/versioning` |
| `/scale/overview` | `/agents/models-and-cost` |
| `/scale/apps` | `/apps/build-an-app` |
| `/scale/dashboards` | `/apps/build-an-app` |
| `/scale/sub-agents-and-intelligence-levels` | `/agents/models-and-cost` |
| `/scale/agent-to-agent-communication` | `/agents/agent-to-agent` |
| `/scale/skills` | `/agents/skills` |
| `/scale/programmatic-tool-calling` | `/agents/deterministic-workflows` |
| `/share/overview` | `/share/share-an-agent` |
| `/share/team-spaces` | `/share/teams` |
| `/share/connected-accounts` | `/agents/integrations` |
| `/share/share-an-agent` | unchanged |
| `/share/templates` | unchanged |
| `/share/locked-templates` | `/share/templates` |
| `/share/when-to-share-what` | `/share/share-an-agent` |
| `/share/hand-over-agents` | `/share/share-an-agent` |
| `/share/use-only` | `/share/share-an-agent` (existing) |
| `/video-series/overview` | `/introduction/philosophy` |
| `/video-series/section-1` | `/introduction/philosophy` |
| `/video-series/section-2` | `/agents/your-first-agent` |
| `/video-series/section-3` | `/agents/models-and-cost` |
| `/video-series/section-4` | `/share/share-an-agent` |
| `/faq` | unchanged |
| `/developer/overview` | unchanged |
| `/admin/overview` | `/admin/workspace-settings` |
| `/admin/users-and-roles` | `/admin/users` |
| `/admin/credits-and-usage` | `/admin/budgets` |
| `/admin/models` | unchanged |
| `/admin/connected-apps-management` | `/admin/integration-permissions` |
| `/admin/slack-apps` | `/admin/slack-and-microsoft-teams` |

Mintlify redirects drop anchors, so fix in-page links (`/scale/dashboards#share-your-dashboard`, `/admin/users-and-roles#organization-defaults`, etc.) at the source.

---

## Open items

Each item has a recommended default the writer uses until someone answers.

1. **"App costs count as chat costs."** CLAUDE.md states it; research found no app-specific cost code (only ADR 0075: a called agent pays for its own run). *Default:* keep the sentence on Build an App, and get engineering confirmation before PR 3 merges.
2. **Agent-to-agent calling for every org.** Rolled out via `ADMIN_ONLY_INTERNAL_TOOLS` (prod value in Infisical, not provable from the repo); "who an agent can reach" unverified against `search_agent`. *Default:* publish the page; drop the "who it can reach" section unless engineering confirms it. Agent map stays out until its flag is removed.
3. **Enterprise member at the personal budget limit** sees **Upgrade Plan**, and there is no request path for personal budget. *Default:* Budgets and Troubleshooting say "ask an admin to raise your weekly budget"; don't mention **Upgrade Plan** for Enterprise; report the button to engineering.
4. **Groups & SCIM rollout.** Still behind the `groups` flag; date unknown. *Default:* publish with a callout ("Rolling out to Enterprise organizations. If you don't see **Groups**, contact Dataleap."); add a changelog entry when the flag is removed.
5. **Built-in tool per-call prices: list or not.** Prices live in seeds and change (e.g. Google Search 3.75, Image Generation 7, Contact Intelligence up to 60, LinkedIn metered). *Default:* don't list numbers; say "some built-in tools use credits per call; the catalog shows the amount".
6. **BYOK: which models an OpenAI-compatible provider can serve.** Decision 8 names OpenAI and Azure OpenAI, but the tile maps only catalog models GLM, Kimi, DeepSeek and Qwen; no direct OpenAI or Azure credential exists. *Default:* keep the Decision 8 wording, and list the servable models exactly as the UI shows them; confirm with engineering whether GPT models can be served this way.
7. **Cursor setup on Connect Your AI Client.** Decision 7 asks for it; the app offers only **Claude Code** and **JSON config**, and `.cursor/mcp.json` with `"type": "http"` is unverified. *Default:* verify against Cursor's current docs before PR 3; if unverified, label the block "JSON config (Cursor and other clients)" without file paths.
8. **Error body shape.** Huma may add `$schema` and `type` to the problem+json body. *Default:* make one live call before PR 5 freezes the example; until then show only `title`, `status`, `detail`, `reason`.
9. **Connect dialog labels.** **Who can use it?** offers **Any team agent** / **Agents you approve** (`frontend/src/components/connection-account-kind.tsx:125-126`); **Team account** / **Personal account** appear only as tags (`:83,89`) and in account details. `share/connected-accounts.mdx` and CLAUDE.md treat the tag names as the options. *Default:* PR 3 rewrites the page around the option labels and mentions the tag names once.
