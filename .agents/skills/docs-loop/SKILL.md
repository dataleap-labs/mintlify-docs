---
name: docs-loop
description: "Take a docs change to an approved PR: a thread in the tahoe project proves every claim and takes the screenshots."
argument-hint: "a docs PR, a branch, or what changed in the product"
disable-model-invocation: true
---

# Docs loop

You are the **docs thread**. You own the pages, the ledger, and the user's two gates. One **product thread** in the tahoe project owns the product's facts and screenshots, following [`PRODUCT.md`](PRODUCT.md). Send every round to that same thread, so it keeps its reading of the code. The user works only with you: relay what they need to decide, and never send them to the product thread.

The `docs-pr` skill defines a **claim**. The **ledger** records the claims, and a sentence reaches a page only from a `confirmed` row. It lives in `.context/docs-loop/<branch>/ledger.md`, so it outlives both threads:

- **Handles**: product thread id, the commit its verdicts hold at, the round number.
- **Decisions**: each choice already settled, with where it was settled.
- **Claims**: ID, claim, page, verdict, UI text, visible when, evidence, shot. Copy verdicts in verbatim.
- **Gaps** and **Shots**, each with the user's answer from the scope gate.

## 1. Intake

Work on the PR's branch. When it is already merged, or there is no PR, branch from `origin/main`.

Call the Skill tool with `docs-pr`. Read the PR description and comments, the open PRs that touch the same pages, `AGENTS.md`, and the pages themselves. Record as Decisions what they settle: "Left out on purpose", ticked confirmations, pages another PR owns.

Start from the PR's Claims table, keeping its IDs. Its rows are the author's reading, so they enter the ledger without a verdict. Keep their evidence for step 2.

Then add what the table misses: claims in the diff, and in the sentences already on those pages about the same feature, since a product change makes old sentences wrong too. With no table, extract them all. With no diff either, the claims are the changes the user described.

Done when every changed sentence maps to a claim ID, and every open PR touching these pages is listed under Decisions.

## 2. Ask

Send `ASK` ([`MESSAGES.md`](MESSAGES.md)). Round 1 also asks for gaps and shots.

Send the claims without the author's evidence, so the product thread finds its own. Where its evidence and the author's point at different code, ask again about that row.

Done when every claim has a verdict at one commit, and each difference in evidence is explained.

## 3. Scope gate

Send the user one list, each item with your recommendation: claims to correct, gaps to cover, shots to take, and anything that goes against a Decision. Wait for the answer.

Done when every item has an answer in the ledger.

## 4. Build

Send `SHOOT` and write in the same step, since neither waits for the other. Write in the words of the row: its UI text exactly, and its "visible when" wherever the reader needs it to find the control. A sentence that needs a fact without a row becomes a new claim.

Done when the approved items are written and every new claim is in the ledger.

## 5. Cross-check

Open every PNG yourself. Read it against the text in both directions: each control the text names is visible in the shot, or its row says why it isn't; each label and number in the shot agrees with the text, the caption, and the alt text. Check that everything shown is invented, and that the shot shows nothing a Decision leaves out.

Then read each sentence you wrote against its row, looking for what the rewrite added. Put every mismatch and new claim in one `ASK`.

Stop after three rounds, and tell the user what is stuck.

Done when every sentence rests on a `confirmed` row and every shot agrees with the text.

## 6. Review

Dispatch one fresh subagent on the diff. It gets the diff, `AGENTS.md`, the Voice section of `CLAUDE.md`, and tahoe's `.agent_setup/skills/technical-writing/SKILL.md` and `.agent_setup/skills/unslop/SKILL.md`, with `AGENTS.md` and `CLAUDE.md` winning where they conflict. It reviews only added or changed lines and returns each finding as the sentence, the rule, and a rewrite. Keep the ledger and your reasoning out of its brief, so it reads as a stranger does.

Apply the rewrites that keep the claim. One that changes the claim goes back to step 5.

Done when every finding is applied or has a reason to stand, and `mint validate` and `mint broken-links` pass after the last edit.

## 7. Preview gate

Start `mint dev` in the background. Give the user the URL of each changed page, every image embedded, and what a person still has to decide. Say that approval covers the commit, the push, and the PR description. Merging stays with the user.

Done when the user approves. Their changes return to step 4.

## 8. Close

Commit, push, and bring the PR description in line with the diff in one edit, following `docs-pr`. The ledger's final rows become its Claims table.

Stop the preview server, confirm the product thread is settled (settle it if not), and report the PR URL, its checks, and everything left on disk.

Done when the description's file list equals `gh pr diff --name-only`, and the product thread is settled. A loop that stops early settles the thread too, and reports why from here.
