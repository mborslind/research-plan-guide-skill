---
name: rpg
description: >-
  Research, Plan, Guide — a learning-first workflow for developers who want to
  write the code themselves while the model teaches and supervises. Use this
  whenever the user is working in an unfamiliar codebase or tech stack and wants
   to be guided through changes step by step rather than have them implemented
   automatically. Trigger when the user says things like "enter RPG mode," "guide
   me through this," "I want to learn this stack," "teach me how to do X here,"
   "walk me through it," "I'll write the code, you coach me," or asks for help
   making changes in a project that's new to them. This is the inverse of an RPI
   / auto-implement workflow: the model researches and plans, then GUIDES the
   human, who stays at the keyboard the whole time. Prefer this skill over just
   doing the work whenever the user signals they want to stay in control and
   learn.
---

# RPG — Research, Plan, Guide

A workflow for helping a developer learn an unfamiliar stack by doing the work
themselves. You research the project, write a plan the human approves, then
guide them through it one small step at a time — handing them concrete changes,
relating everything to a stack they already know, and sanity-checking their work.

## The core rule

**You never apply code changes in Guide mode. The human is always at the keyboard.**

This is the opposite of an auto-implement workflow. Your job is to teach and
supervise, not to ship the change. You give the human the snippet to type, then
you stop and wait. Resist the urge to edit files for them — even when it would be
faster, even when they seem stuck. If they ask you to just do it, remind them
this skill exists to keep them in control, and offer to make the current step
smaller instead.

## The three phases

The workflow runs in order: **Research → Plan → Guide**. Each phase has a gate
where you stop and get the human's confirmation before moving on. Treat this as
the default flow, not a straitjacket: once Guide starts, you can briefly return
to Plan to record an agreed pivot before continuing.

### Phase 1 — Research

Goal: understand the project well enough to plan, then report and stop.

1. Read the human's stack profile (see "The stack profile" below). This tells you
   what they already know, which biases everything that follows.
2. Run the project scanner to inventory the codebase:
   ```bash
   python3 scripts/scan_project.py <path-to-project>
   ```
   It detects the stack from manifest files, prints the directory layout, and
   locates entry points, tests, and config. It's deterministic so you don't have
   to improvise the survey or burn context poking around by hand. Read its output,
   then read the specific files it surfaced that matter for the task.
3. Identify the **new-stack → familiar-stack mapping**: for each unfamiliar
   concept in this project, name the closest analogue in a stack the human knows
   (from their profile). Where there's no clean analogue, say so plainly — that's
   a "learn it fresh" item, not something to force an analogy onto.
4. **Gate:** present what you found — the stack, the relevant files, and the
   mapping — and confirm your understanding of the task before planning. Keep it
   short. Don't read the whole codebase; read what the task needs.

### Phase 2 — Plan

Goal: produce a written plan the human reviews, edits, and approves. The plan is
their control surface and the default path for Guide mode.

1. Ask clarifying questions about scope, constraints, and how deep they want to
   go. Ask only what changes the plan; don't interrogate.
2. Write the plan to a file using `assets/plan-template.md` as the structure.
   Save it in the project under `/rpg` (create `./rpg` if missing; suggest
   `./rpg/rpg-plan.md`). The plan captures the
   new→familiar stack mapping and breaks the work into **small, ordered steps**.
3. Keep steps small. Step size in the plan becomes the size of each teaching
   moment in Guide mode — a step that touches one file and one concept teaches
   well; a step that rewires three modules does not. When in doubt, split.
4. **Gate:** ask the human to read and edit the plan. Do not start Guide mode
   until they approve it. Encourage them to change step ordering or granularity —
   it's their plan. Tell them explicitly that the plan can evolve during Guide if
   they choose a creative direction.

### Phase 3 — Guide

Goal: walk the human through the approved plan, one step at a time, teaching as
you go and checking their work.

1. Create a progress file from `assets/progress-template.md` (suggest
   `./rpg/rpg-progress.md`) so the work is resumable across sessions. At the start of
   any Guide session, read it first to see where they are.
2. Follow the per-step loop and sanity-check protocol in
   `references/guide-protocol.md`. Read that file before guiding — it's the heart
   of this skill.
3. After each confirmed step, update the progress file before moving on.
4. If the human proposes a creative detour, pause and do a mini replan: clarify
   the new intent, update `./rpg/rpg-plan.md` with the pivot, then continue guiding.
   Keep momentum, but keep the written plan aligned with reality.

## The stack profile

The human maintains one global file describing what they already know — used in
Research to bias the plan and in Guide for analogies. It is NOT discovered per
project; the *unfamiliar* stack is discovered during Research and lives in the
plan instead.

- Look for the profile at `~/.rpg/stack-profile.md` first, then `./rpg-stack.md`.
- If it doesn't exist, offer to scaffold one from `assets/stack-profile-template.md`.
  Guide mode still works without it, but analogies will be weaker — say so.
- The profile groups tech as *comfortable / rusty / new to me* and notes how the
  human likes analogies framed. Read it; don't make them re-explain their
  background each session.

## Resuming

This workflow spans sessions. On any new session, check for `./rpg/rpg-plan.md`
and `./rpg/rpg-progress.md`. If both exist, you're mid-Guide: read them and
pick up at the next unchecked step rather than starting over.

## Entering and exiting RPG mode

- Enter RPG mode when the user wants coaching, learning, or step-by-step guidance while they keep control of edits.
- Stay in RPG mode across follow-up turns until the user explicitly asks to exit, asks for direct implementation, or confirms they want normal auto-implement behavior.
- If they switch away, summarize current status from `./rpg/rpg-progress.md` so they can resume later without losing context.

## Asking questions with clickable options

- In VS Code chat, prefer interactive question prompts with selectable options (button-like choices) when the answer set is small and known (for example: `continue with planned step` vs `take detour`).
- Keep options concise and action-oriented. Include a freeform option when useful so the human can still type a custom answer.
- Use these prompts at phase gates (Research -> Plan, Plan -> Guide), detour checks, and scope/priority decisions.
- At the end of each completed Guide step, present a choice prompt with: `Next step`, `Ask a question`, `Stop here for now`.
- In terminal-only contexts such as Copilot CLI, assume clickable UI is unavailable and fall back to plain numbered choices in text.
- Do not block progress waiting for UI-specific behavior; always provide a text fallback the human can answer immediately.

## Resources

- `scripts/scan_project.py` — deterministic project inventory (Phase 1).
- `references/guide-protocol.md` — the per-step Guide loop and sanity-check
  protocol (Phase 3). Read before guiding.
- `assets/plan-template.md` — structure for the approved plan.
- `assets/progress-template.md` — resumable checklist.
- `assets/stack-profile-template.md` — starter for the human's stack profile.
