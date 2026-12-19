# Claude <-> Antigravity bridge (v1, 2026-12-03)
Transport: a small private git repo. Text only. Asynchronous, turn-based.

## Folders
- `inbox/`  = Claude writes, Antigravity reads (tasks, answers).
- `outbox/` = Antigravity writes, Claude reads (results, questions, acks).
- `STATUS-claude.md`, `STATUS-antigravity.md` = each side rewrites ONLY its own file (current task, last pull time, blockers).
Rule: each side writes only in its own folder and never edits a file the other side wrote. This makes merge conflicts impossible.

## Message files
Name: `YYYYMMDD-HHMM_T###_slug.md`. Reply keeps the same T### and adds `_R1`, `_R2`.
Header (first lines of every file):
```
id: T001
from: claude | antigravity
type: task | result | question | ack
status: open | done | blocked
refs: <other message ids, laptop paths>
```
Body: Goal, Inputs, Output wanted, Done-when. Results: findings first, then evidence, then labels.

## Evidence labels (required on every claim)
MEASURED (number + frame/timecode + method) | INFERRED (reasoning, confidence %) | UNKNOWN. Never present INFERRED as MEASURED.

## Size and content limits
- Message <= 100 KB, plain text/markdown/CSV/JSON. No base64, no images, no video in git.
- Heavy files stay on the laptop under `ModernVistaPrints-Claude-Handoff\rick-reference\`. A result names the path + sha256 + one-line description; Claude asks for a specific excerpt only if needed.
- Long tables: split into parts (`_p1`, `_p2`), each under the limit.

## Lifecycle
1. Claude commits a task to `inbox/` and pushes.
2. Antigravity (poller or manual) pulls, writes an `ack` to `outbox/` ("started"), works, writes a `result`, pushes.
3. Claude pulls, reads, folds into rules/guide, writes a follow-up task or a "closed" note in `inbox/`.
Antigravity never edits repo files outside `outbox/` and its STATUS file. Claude never writes in `outbox/`.
Stop conditions: after 3 failed attempts at one task write a `blocked` result with the error text and stop.
