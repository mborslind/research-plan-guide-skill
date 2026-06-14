# AGENTS

Agent guidance for maintaining the RPG skill in this repository.

## What this repo is

- A skill package for Research, Plan, Guide (RPG) mode.
- Primary source of truth: [SKILL.md](SKILL.md).
- Detailed coaching loop: [references/guide-protocol.md](references/guide-protocol.md).
- User-facing scaffolds: [assets/plan-template.md](assets/plan-template.md), [assets/progress-template.md](assets/progress-template.md), [assets/stack-profile-template.md](assets/stack-profile-template.md).
- Project scanner utility: [scripts/scan_project.py](scripts/scan_project.py).

## Core behavior to preserve

- Keep the keyboard rule intact: in Guide mode, the human makes file edits.
- Preserve the phase order and gates: Research -> Plan -> Guide as the default, with a stop for confirmation between phases.
- Allow explicit mini-replanning during Guide when the human makes intentional creative pivots; keep plan/progress files updated.
- Keep verification conversational (human runs checks, agent interprets results).
- Separate correctness feedback from idiom feedback when guiding.

## Editing rules for this repo

- Prefer links to existing docs over duplicating content.
- Keep templates minimal and editable by humans; avoid over-structuring them.
- Keep step granularity small in examples and instructions.
- Keep `scripts/scan_project.py` standard-library only.

## Quick validation checklist

- Frontmatter in [SKILL.md](SKILL.md) remains valid YAML.
- Description in [SKILL.md](SKILL.md) still includes clear trigger phrases.
- Links between [SKILL.md](SKILL.md) and [references/guide-protocol.md](references/guide-protocol.md) stay accurate.
- Assets referenced in [SKILL.md](SKILL.md) exist under [assets](assets).

## Scope note

- This repository has no build, lint, or test harness.
- Do not invent project commands; keep changes focused on chat customization content.
