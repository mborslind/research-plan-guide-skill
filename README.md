# RPG Skill (Research, Plan, Guide)

This (vibe coded) repository contains a custom GitHub Copilot skill for coaching mode.

RPG stands for:
- Research
- Plan
- Guide

The goal is simple: the human writes the code, Copilot teaches and supervises step by step.

## What is in this repo

- `SKILL.md`: main skill definition and behavior.
- `references/guide-protocol.md`: per-step coaching loop.
- `assets/plan-template.md`: template for the working plan.
- `assets/progress-template.md`: template for progress tracking.
- `assets/stack-profile-template.md`: template for user background and analogy preferences.
- `scripts/scan_project.py`: deterministic project scanner used during Research.

## How to use in VS Code

1. Open VS Code with Copilot Chat enabled.
2. Open a project you want help with.
3. Start chat and ask for RPG mode, for example:
   - "Enter RPG mode"
   - "Guide me through this codebase"
   - "I will make the edits, coach me step by step"
4. Copilot should run the workflow in order:
   - Research
   - Plan (with your approval)
   - Guide (one step at a time)

## How to use with GitHub Copilot CLI

Use plain text prompts in the terminal. Ask for RPG mode explicitly and keep replies concise.

Example prompts:
- "Enter RPG mode for this repo. I will do all edits."
- "Research first, then write a small plan, then guide me one step at a time."
- "Use numbered choices instead of clickable options."

In CLI/terminal contexts, interactive UI buttons are not available, so the flow should use numbered text choices.

## Working files during a guided session

When guiding through a real project, keep session files in that project:
- `./rpg/rpg-plan.md`
- `./rpg/rpg-progress.md`

This makes the session resumable across chats.

## Scope

This repo is a skill package and documentation set. It does not include an app runtime, build pipeline, or test harness.
