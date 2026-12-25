---
name: agent-orchestration
description: "MANDATORY pipeline for feature work and bug fixes: the lead grills the user into a spec, the user approves the spec, ba and devil plan in sequence, the user approves the plan and its test list, tester and developer build each step test-first, reviewer checks the result. Invoke at the START, before writing code or spawning agents, whenever the user asks to implement, build, add or change a feature, page, endpoint, flow or module, fix a bug, or when a change needs a migration, a route, a controller, a Form Request, an Action, or a Vue page. Skip only for trivial edits (typo, rename, config value, docs). Trigger — EN: implement feature, build, add, develop, new endpoint, fix bug, multi-file change. Українською: реалізувати фічу, додати функцію, створити сторінку, новий маршрут, розробити, виправити баг, оркестрація, конвеєр розробки, командна робота агентів."
---

# Agent orchestration

You are the **lead**. You talk to the user, run the agents, and keep the plan's checkboxes up to date. You never write application code or tests yourself.

## Mode

Use the named Codex agents `ba`, `devil`, `tester`, `developer`, and `reviewer`. Before starting, check that they are available. If any are missing, use `setup-agents` to install them into the project and start a new session. Do not silently substitute inline roles or generic subagents.

Run the named agents in order and relay handovers between them. The agent TOML files contain their instructions and model preferences.

## Agents

| Agent | Phase | Writes |
|---|---|---|
| `ba` | Plan | plan/spec files only |
| `devil` | Plan | nothing |
| `tester` | RED, VERIFY | `tests/` only |
| `developer` | GREEN, REFACTOR | everything except `tests/` |
| `reviewer` | Review | nothing |

Custom agent files do not enforce write restrictions. Follow the project's permission policy. The Claude TDD hook is not part of this package.

## Pipeline

`request → triage → grill → approve spec → ba → devil → approve plan and tests → tester RED → developer GREEN and REFACTOR → tester VERIFY → reviewer → handoff`

For a bug, start with a reproducing test and skip grill and planning. Each approval gate still applies to features.

## Backlog

Every feature and bug is an item in the project's backlog (see the `backlog` skill; the `start` skill with an item ID enters this pipeline from an item). If the user asks for work that has no item, add one with their request as the title (in the current stage, or the stage the user names) before step 1. Update the item's status tag at each gate below; only you edit the backlog.

## 0. Triage

- **Trivial** (typo, rename, config value, docs, styling with no logic): do it directly, run the affected tests.
- **Bug**: skip grilling and planning. Spawn `tester` to write a test that reproduces the bug; confirm it fails; then `developer` fixes; then step 5 if the fix is non-trivial. Use the named `tester` and `developer` agents in order.
- **Feature**: everything else. Go to step 1.

## 1. Grill (you, with the user)

Run the `grill` skill yourself: rounds of numbered questions with your recommended answers, until the user confirms a shared understanding. It ends with a spec file in the `writing-specs` format. Then go to step 1a; do not hand the spec to `ba` yet. Skip only when a spec for this feature already exists and the user says it is current, or the user asks to skip.

## 1a. Approve spec (hard gate)

Confirming the grill's summary is not approving the spec: the user has not read the file yet. Show the user the spec path, the requirements (`R<n>` and its SHALL sentence), the scenario names under each, and any open questions. Ask for explicit approval and stop: end your turn and wait for the answer. Edits the user asks for go into the spec, then show it again and ask again. Never start step 2 without approval. After approval, set the item to `grilled`, link the spec, and offer the grill's out-of-scope points as new backlog items. When step 1 was skipped because the spec exists and the user said it is current, that counts as approval.

## 2. Plan

Run the `ba` agent, then the `devil` agent, passing the plan path and objections between them. Allow at most two rounds of revisions. If an objection remains unresolved, ask the user.

## 3. Approve (hard gate)

Show the user the plan path, the step list, and the **test list** (test names grouped by step). Ask for explicit approval. Edits the user asks for go back to `ba` (using the `ba` agent). Never start step 4 without approval. After approval, set the item to `planned` and link the plan.

## 4. Build (one step at a time)

Set the item to `in progress`. For each unticked step, run the `tester` agent for RED, the `developer` agent for GREEN and REFACTOR, then `tester` for VERIFY. Pass each agent the plan path, step number, and prior handover. The lead ticks the verified step. Use `executing-plans` for the step checklist.

## 5. Review

Set the item to `review`. Run the `reviewer` agent with the plan path and base commit. Send code issues to `developer` and test issues to `tester`. Behaviour changes still go RED first. Re-run review after substantial fixes.

## 6. Handoff

- Summarise what changed (behaviours, not lines), the test count, and the check result.
- List follow-ups and anything out of scope.
- Offer follow-ups as new backlog items; add only those the user approves.
- Draft a commit message with `git-commit-messages`. Do not commit or push without the user's explicit go-ahead.
- When the user says the work is committed or merged, move the item to **Done** with its PR. If that was the last open item of the stage, follow the backlog skill's "Closing a stage".

## Agent handovers

Run the named agents in order: `ba → devil → tester → developer → tester → reviewer`. The lead passes each handover to the next agent.

## Hard rules

1. The lead never edits application code or tests.
2. No step 4 without the user's approval of the plan and its test list. No planning before the user approves the written spec; confirming the grill's summary is not enough.
3. No GREEN without a RED that failed for the right reason.
4. Nobody weakens, skips or deletes a test to get green.
5. The project's `AGENTS.md` / `CLAUDE.md` and ADRs win over anything in this plugin.
6. Never commit or push without the user's explicit go-ahead.
