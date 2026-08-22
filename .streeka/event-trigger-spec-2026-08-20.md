# Event trigger spec — the re-instrumentation pass

**Date:** 2026-08-20
**Purpose:** What to fix while re-doing the triggers, so the Traction Metrics board can be
rebuilt on top of it afterwards.
**Evidence:** `mixpanel-traction-dashboard-audit-2026-08-20.md` and
`setup-funnel-diagnosis-2026-08-20.md`.
**Naming standard:** `object_action`, snake_case, noun before verb — per
`analytics-tracking/references/event-taxonomy-guide.md`. The existing snake_case events already
follow it. This is a cleanup, not a rewrite.

## Do not delete every Title Case event

The estate is mixed and this is the one trap in the job. Three different things are wearing the
same old-fashioned naming:

- Some old events are **dead** — replaced by a snake_case event in June.
- Some old events are **duplicates** — firing alongside a snake_case twin, double-counting.
- Some old events are **the only instrumentation that action has.** Deleting these loses the
  signal entirely.

Classify before touching anything.

## Priority 1 — stop the double-firing

Two events fire per user action, identical counts since July. This is an app bug, not a
reporting one.

| Retire | Keep | Jul | Aug |
|---|---|---:|---:|
| `SAMI Opened` | `sami_opened` | 591 / 591 | 367 / 367 |
| `SAMI Message Sent` | `sami_message_sent` | 633 / 633 | 374 / 374 |

Remove the Title Case call site in each pair. Until that ships, every SAMI figure on any chart
is roughly double.

## Priority 2 — give the failure events a real reason

This is the cheapest change here and the most valuable. Today the events fire but carry nothing
that explains them:

- `plan_generation_failed` — 27 of 31 report `reason: unknown`
- `auth_failure` — 123 of 134 report `reason: unknown`
- `wearable_connection_failed` — mostly `unknown`, split Garmin 13 / Wahoo 12

**Pass the actual error through.** The real API error code or exception message, not a
categorised guess — categories can be added later once the raw values are known. Without this,
the two known drop-off points can be located and cannot be explained, which is the position
we are in right now.

Also confirm the `silent_attempted` failures (32 users) are background token refresh rather
than anything a user sees. If they are background, tag them so they stop polluting the failure
counts.

## Priority 3 — retire the dead auth events, keep one path

Dead, replaced in June — safe to remove:

| Event | Apr | Jul |
|---|---:|---:|
| `Login button clicked` | 109 | **0** |
| `Streeka Sign In Success (interactive)` | 98 | **1** |

Still firing and overlapping with the snake_case flow — decide one owner for each action:
`Streeka Sign In Success (native password)`, `Streeka Sign Up Success (native password)`,
`Get Started Button Clicked`.

The snake_case auth flow (`auth_started`, `auth_step`, `auth_success`, `auth_failure`,
`auth_abandoned`, `auth_step_back`) is well designed and should be the single source. Keep
`auth_abandoned` firing with its `step` property — it is the event that located the sign-up
drop-off.

## Priority 4 — collapse the "Overall Plan Week N" family

**29 separate event names exist for one interaction:**
`Overall Plan Week 1 Expanded`, `Overall Plan Week 2 Expanded` … `Overall Plan Week 21
Expanded`, plus 14 matching `Contracted` variants. That is roughly **30% of the entire event
vocabulary** (29 of 95 events) spent on expanding a row.

The week number is baked into the event name where it belongs in a property. Two consequences:

- Nothing can be aggregated. "How often do people expand a plan week?" needs 29 events summed.
- **The list grows on its own.** Week 21 exists because a user had a 21-week plan; 13, 14, 16,
  17, 19 and 20 do not exist yet. Every longer plan mints new event names forever.

Replace all 29 with:

```
plan_week_expanded    { week: <int>, plan_length_weeks: <int> }
plan_week_collapsed   { week: <int>, plan_length_weeks: <int> }
```

Same fix pattern applies to `Number / Circles View Toggled` and `Switched page in the Planner`
if they encode state in the name.

## Priority 5 — find the missing third of arrivals

Mixpanel sees **60–70% of RevenueCat's new customers every month**, consistently (60%, 77%,
65%, 61%, 68%, 63%, March to August). Stable, so it is a coverage gap rather than a break.

Most likely `$ae_first_open` fires after SDK initialisation completes, missing users who bounce
before that, or not firing at all on some install paths. Worth confirming during this pass —
it is the reason headcounts cannot currently be taken from Mixpanel.

Related and worth a look while in there: the project carries `$identity_failure_reason` and
`$distinct_id_before_identity` properties, which suggests identity merging is failing for some
users. A user who fails to merge counts as two people and quietly inflates every unique count.

## Keep these — they are working and are the only signal for their action

`Drawer Opened`, `Switched page in the Planner`, `Moved to step in goal setting`,
`Connections Tapped`, `Open Your Goal dialog clicked`, `Account Settings Tapped`,
`Reset my goal button clicked`, `SAMI weekly plan handoff started`.

Rename to snake_case for consistency if convenient, but **not in the same release as the
retirements** — renaming breaks history, and doing both at once makes it impossible to tell a
rename from a regression. Retire first, verify, rename later.

## What the rebuilt board will need

So the triggers support it first time. Four charts, all funnels or trends, no retention reports
used for conversion questions:

1. **Arrivals → account → plan → trial.** Needs `$ae_first_open` fixed (Priority 5),
   `auth_success`, `plan_generated`, `paywall_converted`. Headcount cross-checked against
   RevenueCat.
2. **Where sign-up is lost.** `auth_abandoned` broken down by `step`, plus `auth_failure` by
   `reason` — only useful after Priority 2.
3. **Plan generation success rate.** `plan_generation_started` → `plan_generated` versus
   `plan_generation_failed` by `reason`.
4. **Engagement of people who made it.** `sami_message_sent` and `plan_viewed` — only correct
   after Priority 1.

## Sequence

1. Priorities 1 and 2 ship together — they are small and they unblock everything.
2. Verify for a week that the duplicate pairs stopped and that real reasons are arriving.
3. Priorities 3, 4, 5.
4. **Then** rebuild the board.

Rebuilding the board before step 2 lands just draws prettier versions of the same wrong numbers.
