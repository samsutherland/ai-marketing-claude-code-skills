# Setup funnel diagnosis — where people fail to get started

**Date:** 2026-08-20
**Trigger:** A customer (rider Sam knows personally) volunteered, unprompted, that he and his
partner "were trying to use it but could not get it setup properly."
**Status:** Diagnosis only. No state change made. No product work commissioned.

**Revised 2026-08-20 after Sam challenged the Mixpanel data.** The challenge was correct.
Mixpanel under-counts arrivals by roughly half. The conclusion survives that correction and
gets worse, because the correction enlarges the denominator and leaves the numerator alone.
The primary evidence below is now RevenueCat, which is a separate SDK and a separate pipe.

## Headline, from RevenueCat alone — no Mixpanel involved

**388 people opened Streeka for the first time in 90 days. 13 of them started a trial. 3.4%.**

That is RevenueCat's own Initial Conversion chart, cohorted by first-seen date, 7-day window.
RevenueCat's note on that chart: "For apps that exclusively rely on products with trials, the
initial conversion rate is equal to the trial start rate." So this is the trial start rate.

RevenueCat defines a "customer" as *the person using an app, regardless of whether they have
yet made a purchase* — so "new customer" here means someone who opened the app, not someone
who paid. This is the definition that matters and it is RevenueCat's, not an interpretation.

Stable week by week over the last 60 days, so it is not a spike or an artifact:

| Week ending | New customers | New trials |
|---|---:|---:|
| 30 Jun | 22 | 1 |
| 7 Jul | 12 | 3 |
| 14 Jul | 15 | 1 |
| 21 Jul | 29 | 0 |
| 28 Jul | 8 | 0 |
| 4 Aug | 18 | 2 |
| 11 Aug | 11 | 0 |
| **60-day total** | **153** | **10** |

Four of the last eight complete weeks produced zero trials. The best week converted 3 of 12.

## Why Sam's distrust of Mixpanel was justified, and why it doesn't rescue the conclusion

The two systems were compared directly over the same 90 days:

| | Mixpanel | RevenueCat |
|---|---:|---:|
| People arriving | 217 first opens | 388 new customers |
| Conversions | 13 paywall conversions (60d) | 10 new trials (60d) |

**They agree almost exactly at the bottom and disagree badly at the top.** Mixpanel sees
roughly 56% of arrivals and essentially all of the conversions.

That is the worst possible shape for the argument Sam might have hoped for. If Mixpanel were
under-counting conversions, the funnel would be better than reported. It is under-counting
*arrivals*, so the real funnel is worse than the one reported earlier today. The denominator
nearly doubles and the numerator does not move.

**Use RevenueCat for anything involving how many people showed up.** Mixpanel's absolute
arrival counts should not be quoted.

**Refined 2026-08-20** — see `mixpanel-traction-dashboard-audit-2026-08-20.md`. Mixpanel runs at
a stable 60–70% of RevenueCat every month rather than breaking. A consistent undercount means
its **ratios and trends are usable and its absolute levels are not**, so the ratio-based
conclusions in this file stand.

## What Mixpanel is still good for

Its within-app step data is corroborating rather than load-bearing, and it is the only source
that says anything about *where* inside setup people stop. Treated as directional:

- **The email step in sign-up.** 45 users abandoned at `step: email` over 90 days; only 11
  ever completed an account afterwards. Every recorded abandonment is at that one step.
- **Plan generation failing.** 22 users hit `plan_generation_failed` over 90 days; only 10
  ever got a plan.
- **Android sign-up is worse than iOS** — 46% reach an account against 60%.
- **Device connection is not the gate.** 91% of users who start a connection finish it.
  Failures split evenly Garmin 13 / Wahoo 12 over 60 days.
- **Setup is not one sitting.** Users who reach a plan average about 27 hours to get there.

The ratios are what to use here, not the counts, given the coverage problem above.

## The reasons are not instrumented

- 27 of 31 plan generation failures report `reason: unknown`.
- 123 of 134 sign-up failures report `reason: unknown`.

The events fire without carrying the actual error. The failure points can be located and
**cannot be explained.** Capturing the real error string is the cheapest available change and
everything else depends on it.

This repeats the 2026-08-09 learning one level further in: an event that fires without its
reason is the same as no event.

## Retention is not the story either

RevenueCat active customers run 29–57 a week against 8–30 new customers a week. Active users
were 88 in the 28 days to today against 75 new customers in the same window. The active base is
overwhelmingly made up of people arriving, not people returning.

## What this means for the business case

`state.md` (2026-08-15) says: "The leak is trial conversion and retention, not reach."

**The leak is upstream of the trial.** 96.6% of arrivals never start one, so they were never
in a position to convert or churn. Trial conversion is a real problem operating on a pool of
about 13 people a quarter.

This does not weaken the content-hire argument — it sharpens it. The stated case is that the
hire takes the top of the funnel so Sam's hours move to product, where the conversion problem
lives. This is that problem, measured, from the system Sam already trusts for revenue.

It also sets a sequencing rule: **do not scale demand into a 3.4% start rate.** More reach
mostly buys more people who cannot get going. At the current rate, an extra 100 arrivals is
about 3 trials.

## Recommended next actions

1. **Talk to the rider and his partner.** Two willing people who just failed at exactly this,
   available for free. Watch them do it rather than asking them about it. Statistically
   worthless and the highest-resolution evidence available for what "unknown" means.
2. **Attach real error reasons** to the sign-up and plan-generation failure events. Small, and
   nothing else can be diagnosed without it.
3. **Fix the Mixpanel arrival gap or stop using Mixpanel for volume.** It currently sees about
   half the people who show up, which is worse than having no number.
4. **Then** fix the email step and plan generation.

Sequence matters: 1 and 2 are cheap and make 4 solvable. Doing 4 first is guessing.
