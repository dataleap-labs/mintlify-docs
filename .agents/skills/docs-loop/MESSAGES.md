# Messages

The user talks to the docs thread only. Four messages cross between the threads. Each carries its schema, so the answer comes back as data.

| Message | Direction | Schema |
| --- | --- | --- |
| `ASK` | docs to product | [`schemas/verdict.json`](schemas/verdict.json) |
| `VERDICT` | product to docs | submitted against that schema |
| `SHOOT` | docs to product | [`schemas/shots.json`](schemas/shots.json) |
| `SHOTS` | product to docs | submitted against that schema |

## Launch

Launch the product thread with round 1's `ASK` as its first message:

- `t3_thread_launch`, with `projectId` from the `t3_project_list` row titled `tahoe`
- `interactionMode: "default"`, since plan mode blocks it from writing screenshots
- `workspaceStrategy: { "type": "root" }`: the user's main checkout, on whatever branch it is on. The facts come from `origin/main`.
- `outputSchema`: the contents of `schemas/verdict.json`

Record the thread id in the ledger. Send every later message with `t3_thread_send` (`mode: "queue"`, and that message's `outputSchema`), so rounds reach the product thread one at a time.

## Wait

Your own thread id is `currentThreadId` in `t3_thread_list`. Put it in each message as `Reply-to`.

After sending, do whatever the step allows without the answer. Then call `t3_thread_wait` (`untilOutput: true`, the `runId` the send returned) and, each time it times out, call it again: ending your turn on a timeout leaves the round stranded until the user notices. One wait lasts about 45 seconds whatever `timeoutMs` says. An `ASK` takes a few minutes and a `SHOOT` about ten. The data is in its `output`. The product thread's one-line message may reach you as well, and covers a turn that was cut short.

A run that ended without output has failed. Read its last messages with `t3_thread_read`, fix the message, and send it once more. A second failure goes to the user, from this thread.

## `ASK`

```
ASK round <n>
Read <absolute path to this folder>/PRODUCT.md and follow its ASK section.
Reply-to: <docs thread id>. End with Return: submit, report back, settle.
Ref: origin/main

Claims
C1 | <claim, as one sentence> | <page>
C2 | ...

Decisions (settled, so leave these out of gaps)
- ...

Gaps and shots wanted: <yes, for these features: ... | no>
```

Word each claim as the page does, hedges and all. State it neutrally: a claim phrased as already known comes back confirmed.

## `SHOOT`

```
SHOOT round <n>
Read <absolute path to this folder>/PRODUCT.md and follow its SHOOT section.
Reply-to: <docs thread id>. End with Return: submit, report back, settle.

Shots
S1 | <page and state> | <crop> | proves C1, C4
S2 | ...

Keep out of frame: <what the Decisions leave out>
```

## Without T3 threads

Run the product side as a subagent with tahoe as its directory. Put the same message in its prompt with the schema inline, and send later rounds to the same agent.
