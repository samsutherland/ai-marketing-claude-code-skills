# Onboarding Baseline — frozen 2026-08-22

**Purpose:** the pre-rebuild line. Onboarding is being rebuilt and the Mixpanel tracking points
are changing at the same time. This file freezes what the funnel looked like before either
landed, **with the definitions attached**, so a later comparison can tell a real improvement
from a measurement change.

**Window:** 30 days to 2026-08-22. **Source:** Mixpanel project `3711568`, RevenueCat project
`proj1fe1358b` (AUD). Small-n throughout — every number here is double digits or lower.

## The headline finding — read this first

**13 unique users produced 52 `auth_failure` events in 30 days.** Against 34 users who started
auth, that is roughly a third of everyone attempting to log in, hitting an average of four
failures each.

| Failure reason | Events | Share |
|---|---:|---:|
| `unknown` | 43 | 83% |
| `invalid_credentials` | 6 | 12% |
| `invalid_code` | 3 | 6% |

**83% of auth failures are unclassified.** The app cannot say why they failed, which means the
problem has been invisible rather than absent. Every recorded `auth_abandoned` event in the
window — 9 of them — is at the **email** step.

This reframes the login drop-off. It may not only be that a login wall costs users who never
wanted to sign up. It may be that the wall is failing on people who tried. Those are different
problems with different fixes, and the second one is not solved by redesigning the screen.

**Worth doing before the rebuild ships: classify that `unknown`.** If a third of login attempts
are erroring, no amount of onboarding redesign recovers those users, and the rebuild will get
credit or blame for something it did not change.

## Funnel — new installs only

Ordered funnel, users who first opened the app inside the window:

| Step | Users | Step conversion | Cumulative |
|---|---:|---:|---:|
| First app open | 34 | — | 100% |
| `auth_started` | 28 | 82% | 82% |
| `auth_success` | 23 | 82% | 68% |
| `paywall_converted` (trial start) | 4 | 17% | 12% |

Login is the first step in the product. Everything lost before `auth_success` is lost before the
user has seen anything.

## Raw event volumes — all users, not just new installs

These mix cohorts. Returning users installed before the window are included, which is why
several exceed the 34 first opens. Recorded so the same query can be re-run identically later.

| Event | Unique users |
|---|---:|
| `onboarding_step_completed` | 55 |
| `wearable_connected` | 44 |
| `sami_opened` | 35 |
| `auth_started` | 34 |
| `auth_success` | 29 (all `native_password`) |
| `plan_setup_started` | 25 |
| `plan_generated` | 22 |
| `auth_failure` | 13 |
| `onboarding_stage_viewed` | 3 |
| `onboarding_stage_committed` | 2 |

`auth_started` carries no `method` property — it reads `undefined` for all 34. The
`onboarding_stage_*` events fire for almost nobody (3 and 2 users) while
`onboarding_step_completed` fires for 55, so those two are either new, partial, or dead. **Do not
use `onboarding_stage_viewed` in a comparison funnel.** It reads as zero in an ordered funnel and
will look like a catastrophic regression that never happened.

## Platform split

`$ae_first_open`: iOS 27, Android 6, iPadOS 1. Total 34. Both platforms report — the
RevenueCat/Mixpanel gap is not a missing SDK.

## Business baseline

RevenueCat, AUD, at 2026-08-22:

| Metric | Value |
|---|---:|
| Active subscriptions | 23 |
| Active trials | 9 |
| MRR | $304 |
| Revenue, last 28 days | $488 |
| New customers, last 28 days | 69 |
| Active users, last 28 days | 88 |
| Trial starts, 2026 YTD | 26 |
| Trial → paid, 2026 YTD | 10 converted, 12 expired, 4 pending (38.5% headline, 45% of resolved) |
| Churn, Q2 2026 | 26 actives, 13 churned, 50% quarterly |

**The unresolved discrepancy:** RevenueCat 69 new customers in 28 days against Mixpanel 34 first
opens in 30. If RevenueCat's is the true install count, download-to-login loses 67%, not 32%.
Sam is fixing this, mostly on the Mixpanel side.

## How to compare after the rebuild

The tracking points are changing, so a naive before/after on event names will be wrong. Compare
these instead, in this order:

1. **Trial starts per calendar week, absolute.** Survives any renaming. This is the number that
   matters and the one the ads CAC ceiling depends on. Current line: **4 trial starts from new
   installs in 30 days**, 26 in 2026 to date.
2. **RevenueCat new customers → RevenueCat trial starts.** Entirely outside Mixpanel, so the
   tracking change cannot contaminate it. Current line: 69 → roughly 7-9 per 28 days.
3. **Auth failure rate**, once `unknown` is classified. Current line: 13 users, 52 events.
4. **Mixpanel step conversions**, last and least. Only valid where an old event maps cleanly to
   a new one. Write down the mapping when the new events ship, or this comparison is lost.

## Traps

- **A measurement change can look exactly like an improvement.** If the new tracking fires
  `first_open` later in the launch sequence, the denominator shrinks and every downstream rate
  rises with no real change. Check absolute trial starts before believing any rate improvement.
- **Both changes land close together.** Onboarding ships first, tracking follows. Attribution
  between the two will be partial at best. Accept it, and lean on the RevenueCat-only numbers,
  which neither change touches.
- **Everything here is small-n.** 4 trial starts is not a rate, it is four events. Two months of
  post-rebuild data before drawing a conclusion, not two weeks.
