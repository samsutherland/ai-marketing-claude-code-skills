---
id: 2026-11-28-peaks-countdown-meta
title: Peaks Challenge countdown (Meta, event-timed)
status: approved
owner: Sam
created: 2026-11-28
updated: 2026-11-28
decision_date: 2027-01-18
workstream: demand
objective: Find out whether cyclists with a dated event respond to a countdown ad, and whether an event page gets them to install where the plain App Store listing didn't
primary_metric: landing_page_app_store_tap_rate
baseline: null
target: under A$2 per landing-page view, and 15%+ of page visitors tap through to the store
approval_required: true
---

# Campaign: Peaks Challenge countdown

## Decision

Proceed or stop on **event-timed ads** as Streeka's repeatable paid format. If it works for
Peaks, the same format runs for every big event on the calendar at its ~12-week mark.

## Audience and Trigger

- Audience: cyclists 30–55 in Victoria and NSW, interests in road cycling, gran fondo, Garmin,
  Wahoo, Zwift, Strava, Bicycle Network.
- Trigger: entered (or thinking about) Peaks Challenge Falls Creek, Sunday 7 March 2027.
- Existing belief: "I'll follow a plan and hope the weeks go to plan."
- Action to change: tap through to `streeka.com/peaks`, then install and set Peaks as the goal.

## Hypothesis

If we show riders with a fixed event date a countdown and the promise "we'll get you to the start
line ready", more will click and install than with general ads, because the deadline makes the
worry concrete and the event page sells before the App Store does.

## Why this test, after the ChatGPT probe

The ChatGPT probe (paused 2026-11-28) got clicks and App Store page views but almost no installs.
The listing was the weak step. This test adds an event page between the ad and the store, and
waits for the new release + refreshed listing.

## Positioning and Guardrails

- Core message: "{N} weeks til Peaks. We'll get you to the start line ready. The finish is yours."
- Proof: Bicycling Australia review quote.
- Claims requiring verification: trial wording, dated event goal in onboarding, price.
- Voice: `context.md` rules. Chat with SAMI; no "AI-powered" lead.
- What not to say: anything implying an official Peaks/Bicycle Network plan; no event logos.

## Setup (Meta, Stage 1, same shape as the paused July Bowral plan)

- Objective: Traffic, optimise for landing-page views. Not installs: Meta can't see installs
  without its SDK in the app, and the budget is too small to learn from them anyway.
- One ad set, 3 ads (`.streeka/ads-peaks-countdown-2026-11.md`), Advantage+ placements.
- Exclude existing customers (upload list) if available.
- **Budget: A$250 total, ~A$20/day, ~12–13 days.**

## Deliverables

| ID | Deliverable | Skill or workflow | Owner | Depends on | Status | Deadline | Approval gate | Artifact |
|---|---|---|---|---|---|---|---|---|
| D1 | Landing page copy | copywriting | agent | none | ready_for_approval | 2026-12-05 | customer-facing copy | `.streeka/landing-page-peaks-2027.md` |
| D2 | Ad copy (3 ads) | ad-creative | agent | none | ready_for_approval | 2026-12-05 | customer-facing copy | `.streeka/ads-peaks-countdown-2026-11.md` |
| D3 | Build `/peaks` page on streeka-site, with countdown + tap event | dev | agent/Sam | D1 | not_started | 2026-12-10 | publish | |
| D4 | App Store Connect campaign link `ct=meta_peaks` | — | Sam | none | not_started | 2026-12-10 | — | |
| D5 | Creative: climbing footage + countdown text; SAMI chat screenshot from new release | video | Sam/agent | new release | not_started | 2026-12-12 | publish | |
| D6 | Meta ad account + campaign built, paused | paid-ads | Sam, agent guiding | D3–D5 | not_started | 2026-12-12 | — | |
| D7 | Start spend | — | Sam | D6, new release live | approved | ~2026-12-14 | spend approved below | |
| D8 | Weekly readout + Monday countdown number swap | — | agent | D7 | not_started | weekly | — | |

## Instrumentation

- Primary: page tap-through rate (store-button taps ÷ landing-page views), site analytics.
- Leading: CPC, cost per landing-page view, CTR (Meta).
- Installs: App Store Connect → Campaigns → `meta_peaks`. Expect "not enough data" at low volume,
  as with ChatGPT; RevenueCat new customers during the flight is a hint, not proof.
- Measurement window: flight + 3 weeks for trials (paywall shows week 2–3).
- Known limitation: A$250 can show whether the ad and page work. It can't prove cost per trial.

## Decision Rule

- Scale (new approval): cost per landing-page view under A$2 and 15%+ tap through to the store,
  with a visible install lift. Then roll the format to the next events.
- Change: cheap clicks but low tap-through → fix the page, not the ad.
- Stop: cost per landing-page view over A$4 after A$100 (that's the ChatGPT result again).

## Approval Log

| Date | Gate | Requested by | Decision | Notes |
|---|---|---|---|---|
| 2026-11-28 | plan + spend | Sam | **approved** | Meta, ~A$250 total. Tagline: "We'll get you to the start line ready. The finish is yours." Draft page + ads now; launch with the new release. Any increase is a new approval. |

## Results

Complete after the measurement window.

## Learning and Next Decision

- Next decision: 2027-01-18 (three weeks after a mid-December flight ends). Next events to slot in
  if it works: find each one's ~12-week mark on the AU calendar.
