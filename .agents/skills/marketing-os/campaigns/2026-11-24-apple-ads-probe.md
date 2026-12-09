---
id: 2026-11-24-apple-ads-probe
title: Apple Ads first probe (App Store search, Australia)
status: live
owner: Sam
created: 2026-11-24
updated: 2026-12-09
decision_date: 2027-01-22
workstream: demand
objective: Find out whether App Store search buys trial starts below the cost ceiling
primary_metric: cost_per_trial_start
baseline: null
target: under $31 AUD per trial start
approval_required: true
---

# Campaign: Apple Ads first probe

## Decision

Proceed or stop on paid App Store search as Streeka's first paid channel. This test answers one
question: does a paid install from App Store search become a trial for less than $31?

## Why Apple Ads before Meta

- People searching "cycling coach" in the App Store already want the thing. Meta has to create
  that intent.
- Measurement is already built. Since 1.2.7 (released 2026-11-24) the app calls
  `Purchases.enableAdServicesAttributionTokenCollection()` (StreekaMono commit 4eb147c,
  `lib/services/revenue_cat_service.dart`). RevenueCat stores the Apple Ads campaign, ad group
  and keyword on each customer, **for good**, so a trial that starts in week 3 is still credited.
- This matters because the paywall shows in week 2–3, not at install (Sam, 2026-11-11). The
  AdAttributionKit postback's first window closes on day 2, so it will mostly report "no trial"
  for real trial starters. **Use RevenueCat's Apple Ads attribution as the readout, not the
  postbacks.**

## Audience and Trigger

- Audience: iPhone users in Australia searching the App Store for cycling training.
- Trigger: actively looking for a training app or coach.
- Action to change: install, then start a trial in week 2–3.

## Campaign structure (Apple Ads Advanced, Search Results only)

One campaign, Australia, AUD. Four ad groups so the readout separates intent levels. Ad creative is
the App Store product page itself (default ad). Custom product pages are a later step.

| Ad group | Match | Keywords (starting list) | Starting max CPT |
|---|---|---|---|
| Brand | Exact | streeka, streeka cycling, sami coach | low; defend only |
| Category | Exact | cycling coach, cycling training, cycling training plan, bike training plan, ai cycling coach, cycling coach app, road cycling training, cycling workouts | Apple's suggested bid |
| Competitor | Exact | trainerroad, trainingpeaks, join cycling, xert, wahoo systm | below suggested; test only |
| Discovery | Search Match on, plus broad versions of Category | — | low; mine search terms weekly |

- Add each ad group's exact keywords as **negative exact** in Discovery so traffic isn't
  double-counted.
- Negative keywords from day one: free, zwift game, peloton, spin class, bike shop, bike
  repair, strava (Streeka has no direct Strava connection; don't buy that intent).
- Age/gender/device: no restriction. iPhone only (iPad installs are rare and skew the CPI).

Starting keyword list is a hypothesis. Apple's suggested bids and search popularity in the
console replace guesses; prune anything with no impressions after a week.

## Budget and kill rules

From `streeka-paid-ads/references/economics.md`. Recompute the ceiling after the 2026-11-29
re-check if the live numbers have moved.

- **Total budget cap: $600 AUD**, set as the campaign lifetime budget in Apple Ads.
- **Daily cap: $20 AUD**, so the money spreads over about four weeks.
- **Flight:** four weeks of spend, then a two-week wait before the readout, because trial starts
  lag install by 1–3 weeks.
- **Kill early** if $200 is spent with zero trial starts from Apple Ads installs (by RevenueCat
  attribution, allowing for the lag: judge this only on installs at least 3 weeks old).
- **Kill early** if cost per trial start is over $60 after 5 attributed trial starts.
- **Continue** only if cost per trial start is under $31 and the paid trials convert to paid
  at a rate within reach of organic (~45%).

## Positioning and Guardrails

- The ad is the App Store listing. Before launch, check that the listing title, subtitle and
  first three screenshots say the current message (chat with SAMI; explains why your training
  changes). Apple Ads pulls from it directly.
- Competitor keywords: Apple shows Streeka's own listing, never the competitor's name.
  Keep it that way. No custom text claiming comparison.

## Deliverables

| ID | Deliverable | Owner | Depends on | Status | Approval gate |
|---|---|---|---|---|---|
| D1 | Apple Ads account (Advanced), linked to Streeka's App Store Connect team, billing in AUD | Sam | none | done | — Created 2026-11-24; Apple's organisation review cleared night of 2026-11-27 (Sam, 2026-11-28). |
| D2 | Turn on the Apple Ads integration in RevenueCat and confirm a test install shows attribution | Sam / agent | D1 | in_progress | — Basic integration added and Active 2026-12-09 (app sends the AdServices token since 1.2.7). Advanced connected 2026-12-09 by Sam via Sign in with Apple, **Read Only** access. Why it matters: per RevenueCat docs, Basic shows campaign, ad group and keyword as "Unspecified", so the per-group readout needs Advanced. Grant **Read Only** when authorising (RevenueCat's recommended level). Data can take up to 7 days to appear. First real attributed install still to confirm after launch. |
| D3 | Build campaign + ad groups + keywords above, **paused** | agent with Sam signed in | D1 | done | — Built and paused 2026-12-09. See "As built" below. |
| D4 | Check the App Store listing matches the current message | agent | none | not_started | customer-facing copy |
| D5 | Start spend | Sam | D1–D4 | done | Activated 2026-12-09 ~19:40 AEDT on Sam's word ("launch it today"). Campaign runs 9 Dec 8:00 PM → 8 Jan 2027 8:00 PM Sydney (30 days × A$20 = A$600 max). Status at launch: "App pending review" (Apple's review), A$0 spent. |
| D6 | Weekly readout (spend, installs, attributed trials, cost per trial) | agent | D5 | not_started | — |

## Instrumentation

- Primary metric: cost per trial start = Apple Ads spend ÷ RevenueCat trial starts whose
  customer carries Apple Ads attribution.
- Leading indicators: cost per tap, tap-through rate, cost per install (Apple Ads console);
  sign-in and plan-generated rates for attributed users (Mixpanel, once the identity join is
  confirmed on 10 users).
- Attribution method: AdServices token → RevenueCat (per user, campaign/ad group/keyword).
  AdAttributionKit postbacks are a cross-check only.
- Measurement window: installs from launch to week 4, trials counted to week 6.
- Known limitations: small numbers. At $20/day and a guessed $4 cost per install, that's ~140
  installs; at the recent new-customer-to-trial rate (~7%, possibly lower: zero new trials
  2–24 Nov) that's ~10 trials, which is just enough to read. If the trial rate really is near
  zero, the test will show it fast and cheaply.

## Decision Rule

- Scale if: cost per trial start under $31 with at least 10 attributed trials. Scaling is a
  new approval.
- Change if: installs are cheap but few trial — that's a product/onboarding problem, not an
  ads problem. Pause and fix the funnel.
- Stop if: either kill rule fires, or cost per install alone exceeds $6.60.

## As built (2026-12-09)

Campaign **AU Search Probe Dec 2026**, ID 2145302721, in the "Streeka Ads_ads" campaign group. Status **Paused**, A$0 spent.

- Search Results, Australia only, Manage Bids (manual CPT). Default product page as the ad, iPhone.
- **Daily budget A$20. Launched: start 9 Dec 2026 8:00 PM, end 8 Jan 2027 8:00 PM (30 days).** (Built with 31 Dec–30 Jan placeholders.) Apple no longer offers a lifetime
  budget on new campaigns, so the A$600 cap is enforced as daily budget × days: with an end date set, Apple
  won't spend more than days × daily budget. Creating a campaign in this console starts it immediately
  (there's no "create paused"), so the start date was set in the future and the campaign paused right after.
- **When switching it on: set the end date to 30 days after that day** (start date can't change once
  running), or the test gets fewer days.
- Campaign negatives (broad): free, zwift game, peloton, spin class, bike shop, bike repair, strava.

| Ad group | Search Match | Default max CPT | Keywords |
|---|---|---:|---|
| Category - Exact | off | A$1.98 (Apple's suggested) | 8 exact, list above |
| Brand - Exact | off | A$0.50 | streeka, streeka cycling, sami coach |
| Competitor - Exact | off | A$1.20 | trainerroad, trainingpeaks, join cycling, xert, wahoo systm |
| Discovery - Broad + Search Match | on | A$1.00 | broad versions of the 8 Category terms; all 16 exact terms as exact negatives |

All ad groups start 31 Dec 2026. Apple's popularity rating for almost every keyword is 1 of 5 dots
(cycling training and xert: 2). Expect low volume; Search Match in Discovery is where reach will come from.
Apple's suggested keywords (strava, garmin, runna, running app, zwift) were not added.

## Approval Log

| Date | Gate | Requested by | Decision | Notes |
|---|---|---|---|---|
| 2026-11-24 | plan | Sam | asked to set up and run | "Let's get Apple App Store ads set up and running". |
| 2026-11-24 | spend | Sam | **approved** | $600 AUD lifetime cap, $20/day, Australia, Search Results only. Start as soon as built, not waiting for the 29 Nov check. Any increase is a new approval. |
| 2026-12-09 | spend | Sam | **launched** | "launch it today". Dates moved to 9 Dec–8 Jan; ad groups' start moved to 9 Dec; campaign activated. Caps unchanged. |
| 2026-12-09 | build | Sam | **build paused** | Sam: "set up the Apple campaign paused". Billing added by Sam. Built as above, paused, A$0 spent. Starting spend still waits for Sam. |
| 2026-11-28 | timing | Sam | **hold spend** | Wait for the next release (big quality improvement) and refreshed App Store listing before starting. ChatGPT probe showed clicks reach the page but don't install, so don't pay to send people to the old listing. Caps unchanged. |

## Results

- 2026-12-09: Apple applied a **US$100 promo credit** to the account (Sam forwarded Apple's email). It reduces cash cost only. Caps unchanged (A$20/day, 30 days). Judge cost per trial on **gross spend including the credit**, because the credit won't be there when scaling. Account billing currency not yet confirmed: if it's USD, A$20/day is really US$20/day. Check 10 Dec.

Complete after the measurement window.

## Learning and Next Decision

- Next decision: 2027-01-22 (flight ends 8 Jan, plus two weeks for trials that start in week 2–3). Kill rules apply throughout.
