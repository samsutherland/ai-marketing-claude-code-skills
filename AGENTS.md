# MarketingBrain Agent Contract

This file is the vendor-neutral entry point for AI agents working in this repository. Treat it as canonical. Vendor-specific instruction files may point here, but must not duplicate these rules.

## Scope

- For Streeka marketing work, use the operating system in `marketing-os/` and the specialist skills in this repository.
- For skill-library maintenance, do not apply Streeka product assumptions unless the task explicitly concerns Streeka.
- Follow the user's current request over repository defaults.

## Start Here

For every Streeka marketing task:

1. Read `marketing-os/context.md`.
2. Read `marketing-os/state.md`.
3. If the request coordinates priorities, campaigns, or multiple skills, read `streeka-marketing-chief-of-staff/SKILL.md` completely and follow it.
4. Load only the task-specific `SKILL.md` files needed for the work. Read each selected skill completely before acting.
5. Read `marketing-os/learnings.md` when choosing an angle, channel, experiment, or next action.
6. Read the active campaign record under `marketing-os/campaigns/` when one exists.
7. Read `marketing-os/measurement.md` before stating or relying on any performance number.

Do not bulk-load every skill. The repository contains specialists, not a swarm of persistent agents.

## Source Precedence

When sources disagree, use this order:

1. The user's current instruction
2. An approved active campaign record
3. `marketing-os/state.md`
4. `marketing-os/context.md`
5. A newer dated specialist document in `.streeka/`
6. Older plans and `.streeka/session-notes.md`

Call out material conflicts. Do not silently blend old and new positioning.

## Operating Model

- Start from a business outcome, not a content format or skill name.
- Define one primary metric and a decision rule before proposing execution.
- Reuse existing research, copy, assets, funnels, and automation before creating more.
- Route work through stable workstreams: Demand, Conversion, Retention, and Intelligence.
- Use specialist skills as callable expertise underneath those workstreams.
- Record multi-step campaigns using `marketing-os/campaigns/_template.md`.
- Update `marketing-os/state.md` when approved work changes active priorities or status.
- Add to `marketing-os/learnings.md` only when evidence supports a durable lesson.

## Action and Approval Boundaries

Read-only analysis, local drafts, and local validation may proceed without approval.

Require explicit user approval immediately before:

- Publishing or scheduling public content
- Sending email, outreach, DMs, or notifications
- Starting paid spend or changing a live campaign budget
- Deploying a website or changing production data
- Changing public positioning, pricing, or customer-facing claims
- Deleting material files or records

An approval to plan is not an approval to publish. Record required gates in the campaign file.

## Accuracy Rules

- Never invent product capabilities, integrations, customer quotes, results, or competitor facts.
- Query the databases named in `marketing-os/measurement.md` for performance numbers. Prefer them over any figure written into a plan, campaign record, or `.streeka/` document.
- Preserve the accuracy constraints in `marketing-os/context.md`.
- Distinguish verified facts, reasonable inferences, and open assumptions.
- For current external facts, browse and cite the source.
- Use the gstack `/browse` skill for all web browsing. Do not use Claude-in-Chrome tools.

## Completion Contract

For campaign work, finish with:

- Outcome and current status
- Files or artifacts created or changed
- Evidence or validation performed
- Approval still required
- Metric and next decision point

For analysis-only requests, do not mutate project state unless the user also asks for changes.

