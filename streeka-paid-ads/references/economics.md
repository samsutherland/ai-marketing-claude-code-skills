# Streeka Paid Acquisition Economics

**Verified:** 2026-08-22, from RevenueCat project `proj1fe1358b` (AUD) and Mixpanel project
`3711568`. Small-n. Re-query before every spend decision — this file records the method and
the numbers as at that date, and both will move.

## The chain

    installs -> trial starts -> paid subscribers -> months retained

| Link | Observed | Source |
|---|---|---|
| Install → trial start | 7 / 33 = **21%** (30 days to 2026-08-22) | Mixpanel: `$ae_first_open` 33, `paywall_shown` 31, `paywall_converted` 7 |
| Trial → paid | 10 converted, 12 expired, 4 pending = **38.5% headline, 45% of resolved** (2026 YTD, 26 trial starts) | RevenueCat `trial_conversion_rate` |
| Months retained | 50% churn in Q2 2026 (26 actives, 13 churned) → **~4-5 months average life** | RevenueCat `churn`, quarterly |
| Net per subscriber-month | **~$23.50 AUD** on the $29 list price after store commission | `state.md` business baseline, pinned 2026-08-15 |

Q3 to date shows 14.3% churn on 21 actives, but the quarter is incomplete and cannot be
annualised. Use the Q2 figure until Q3 closes.

## Derived ceilings

Gross value of one paid subscriber: `$23.50 × 4.4 months ≈ $103`.

On a **three-month payback rule** — the right discipline for a bootstrapped business with no
outside capital — the most that can be paid for one paid subscriber is `3 × $23.50 = $70`.

Working back up the chain:

| Ceiling | Value | Working |
|---|---:|---|
| Max CAC per paid subscriber | **$70** | 3 months of net revenue |
| Max cost per trial start | **$31** | $70 × 45% trial→paid |
| Max cost per install | **$6.60** | $31 × 21% install→trial |

Meta app-install costs in Australia for a fitness or health app typically land in the
$3-8 range. **Streeka's ceiling sits inside that range, not comfortably above it.** Paid
acquisition is therefore marginal at today's rates, not obviously good and not obviously
dead. That is the honest position. Verify actual CPI from live delivery rather than from
this estimate before drawing a conclusion.

## Two changes in flight that invalidate the rates above

Sam confirmed on 2026-08-22 that he is (a) rebuilding onboarding to fix the download-to-logged-in
drop, and (b) fixing the Mixpanel/RevenueCat attribution gap, mostly on the Mixpanel side.

Both move the install-to-trial rate, which is the input to every ceiling on this page. **Do not
start spend against the current numbers.** Re-derive after both land.

**Sequence set by Sam, 2026-08-22:** onboarding ships first, tracking follows. Attribution
between the two will be partial, which is accepted. The pre-rebuild line is frozen in
`.streeka/onboarding-baseline-2026-08-22.md` with event definitions attached.

When re-deriving the ceiling afterwards, use **absolute trial starts** and the
**RevenueCat-only** chain. Both sit outside Mixpanel and are the only figures the tracking
change cannot contaminate. A rate that improves because the denominator moved is not an
improvement, and it would raise the CAC ceiling on a fiction.

### What the funnel says today

Mixpanel, 30 days to 2026-08-22, unique users:

| Step | Users | Step conversion |
|---|---:|---:|
| First app open | 34 | — |
| `auth_started` | 28 | 82% |
| `auth_success` | 23 | 82% |
| `paywall_converted` | 4 | 17% |

Download to logged in loses 32%. **Logged in to trial start loses 83%.** On the data that
currently exists, the step after login is by far the worse of the two. That does not make the
onboarding rebuild wrong — see the discrepancy below, which can hide a much larger loss before
`$ae_first_open` ever fires — but it is worth knowing before deciding which step the redesign
is aimed at.

All 9 recorded `auth_abandoned` events in the window are at the **email** step. Nothing
abandons anywhere else in auth.

## The discrepancy that decides it

RevenueCat reports **69 new customers in 28 days**. Mixpanel reports **33 first opens in 30
days**. These should be close and they are not.

- If Mixpanel is right, install → trial is 21% and the ceiling per install is $6.60.
- If RevenueCat is right, install → trial is ~10% and the ceiling per install is **$3.10**,
  which is at or below the floor of plausible Meta CPI. Paid installs would lose money on
  every unit.

**It is not a missing platform.** Checked 2026-08-22: `$ae_first_open` fires on iOS (27),
Android (6) and iPadOS (1), totalling all 34. Both platforms report.

That leaves RevenueCat creating an anonymous customer on first SDK initialisation for users who
never reach a tracked screen, or Mixpanel losing first-session events to initialisation ordering.
Sam is fixing this, mostly on the Mixpanel side. **Resolve it before any spend.** It decides
whether the drop-off being redesigned is 32% or 67%, and whether paid acquisition clears its
ceiling at all.

## Sizing a first test

To learn whether real cost per trial start is under $31, roughly 10 trial starts are needed
before the number means anything. At the ceiling that is ~$310 of spend; budget **$600 over
three weeks at ~$30/day** so the test can survive being twice as expensive as hoped and still
produce a readable answer.

Kill rules to agree before launch:

- **Kill at $600 spent**, whatever the result.
- **Kill early** if cost per trial start exceeds $60 after 5 trial starts — that is double
  the ceiling and no bid change recovers it.
- **Continue** only if cost per trial start is under $31 *and* the trial → paid rate of the
  paid cohort is within reach of the 45% organic rate. Paid traffic converting worse than
  organic is the normal outcome, and it moves the ceiling down.

## What must not be done with these numbers

- **Do not divide MRR by subscriber count.** A good portion of the 23 active subscriptions
  sit on a legacy $5/month launch price. The blended ~$13 describes legacy customers and says
  nothing about the next subscriber. An earlier break-even figure derived that way was wrong
  and was withdrawn on 2026-08-15.
- **Do not treat 26 trial starts as a stable base rate.** Every rate on this page rests on
  double-digit counts. Report confidence honestly and prefer decision rules that stay correct
  under a wide error bar.
- **Do not present a before/after on total trial starts as attribution.** Without the signal
  work in `setup.md` it is correlational, and other things move at the same time.
