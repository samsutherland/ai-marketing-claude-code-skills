---
name: streeka-paid-ads
description: Run and manage paid acquisition for Streeka using the Claude Ads engine in `claude-ads/`, wired to Streeka's real revenue and product data (RevenueCat, Mixpanel) instead of a store. Use when the user asks about running ads, Meta or Apple Search Ads, paid acquisition, CAC, CPI, ad creative from the organic library, or whether paid spend is worth starting.
---

# Streeka Paid Ads

Streeka's adaptation of the Cat Labs "Claude + Shopify + Meta Ads" setup. Streeka has no
store, so the Shopify half of that stack is replaced by the two systems that actually hold
Streeka's money and funnel data.

| Cat Labs piece | Streeka equivalent |
|---|---|
| Claude Ads plugin — the audit and optimisation engine | `claude-ads/` in this repo. Use it as-is. Do not re-implement it. |
| Shopify — source-of-truth revenue | **RevenueCat** MCP, project `proj1fe1358b` (AUD) — subscriptions, trials, MRR, churn, trial conversion |
| — (no Shopify equivalent) | **Mixpanel** MCP, project `3711568` — install → auth → paywall → trial funnel |
| Meta Ads connector | Not connected yet. See `references/setup.md`. |
| Product/inventory data | `marketing-os/context.md` for positioning, `measurement.md` for the organic reel databases |

This skill owns three things the Claude Ads engine cannot know: Streeka's unit economics,
Streeka's approval gates, and the fact that **Streeka currently cannot attribute a paid
click to a trial start.** Read all three before proposing spend.

## Read first

1. `AGENTS.md` — approval boundaries. Starting paid spend and changing a live budget both
   require Sam's explicit approval immediately beforehand.
2. `marketing-os/state.md` — current priorities and the pinned business baseline.
3. `marketing-os/measurement.md` — what the organic numbers mean and where they break.
4. `references/economics.md` — the CAC ceiling and how it was derived.
5. `references/attribution.md` — what AdAttributionKit returns at Streeka's volume.
6. `references/setup.md` — connector and instrumentation prerequisites.
7. `claude-ads/ads/SKILL.md` — the engine contract, when running an actual audit or plan.

## Attribution — AdAttributionKit, in progress

Sam is adding **AdAttributionKit** to the iOS app (decided 2026-08-22). That closes the gap
that previously made paid spend unmeasurable. Read `references/attribution.md` before
planning any campaign or automation — it records what the framework actually returns at
Streeka's volume, verified against Apple's documentation.

The three facts that constrain everything downstream:

- **Optimise on cost per trial start.** Trial start lands in conversion window 1 (days 0-2),
  the only window with fine granularity and the only one sent at the lowest privacy tier.
  Paid conversion lands in window 3 and arrives around day 36-41 as a low/medium/high bucket.
- **Expect campaign-level resolution, not ad-level.** At Streeka's crowd size the postback
  data tier will likely be 0 or 1, which forces the two-digit source identifier. Per-ad
  attribution needs Tier 2+. Put the creative concept in the first two digits.
- **The fastest possible feedback loop is about 3 days** — window 1 closes on day 2, then a
  random 24-48 hour delay, shortened only by locking the postback on trial start.

Until postbacks are flowing, a campaign readout is a before/after on total trial starts. That
is correlational, not attribution. Say which one a given number is. Never blur them.

## Do not start spend yet — two changes in flight

As of 2026-08-22 Sam is rebuilding onboarding and fixing the Mixpanel/RevenueCat attribution
gap. Both move the install-to-trial rate, and that rate is the input to every CAC ceiling
below. Any campaign planned against today's numbers is planned against a rate that is about
to change for two reasons at once.

Sequence matters: **tracking fix first, a week of clean baseline, then onboarding.** The
tracking fix changes the denominator and the onboarding change changes the numerator. Landing
them together makes the result uninterpretable. If onboarding ships first, freeze a dated
baseline before either lands. Detail in `references/economics.md`.

This is not a delay to work around. AdAttributionKit has to be built anyway, and a campaign
launched into a funnel that is mid-rebuild would be measuring the rebuild, not the ads.

## Streeka's unit economics — recompute, don't trust these

Figures verified 2026-08-22 from RevenueCat and Mixpanel. They are small-n and move fast.
Re-query before any spend decision; treat the numbers below as the method, not the answer.

| Step | Rate | Source |
|---|---|---|
| Install → trial start | ~21% (7 of 33, 30d) | Mixpanel `$ae_first_open` → `paywall_converted` |
| Trial → paid | ~38-45% (10 conv, 12 expired, 4 pending, 2026 YTD) | RevenueCat `trial_conversion_rate` |
| Paid subscription life | ~4-5 months (50% quarterly churn, Q2 2026) | RevenueCat `churn` |
| Net revenue per new sub | ~$23.50/mo AUD | $29 list less store commission |

That chain gives a **CAC ceiling of roughly $70 per paid subscriber, $31 per trial start,
$6.60 per install** on a three-month payback rule. Working from `references/economics.md`.

Two warnings that change the answer:

- **The install denominator is contested.** RevenueCat reported 69 new customers in 28 days;
  Mixpanel reported 33 first opens over 30. If RevenueCat's is the true install count, the
  install → trial rate halves to ~10% and the CAC ceiling per install drops to ~$3.10, which
  is below plausible Meta CPI in Australia. **Resolve this before spending.** It is the
  difference between a viable channel and a guaranteed loss.
- **Never divide MRR by subscriber count.** Many of the 23 active subscriptions are on a
  legacy $5/month launch price. The blended figure describes history, not the next customer.

## What paid can and cannot fix

Streeka's volume problem is real: 26 trial starts in the whole of 2026 to date. Trial → paid
at ~45% is healthy. Retention at 50% quarterly churn is the weak link, and churn is a product
problem that more spend makes more expensive, not cheaper.

So: paid acquisition is a **volume lever on a funnel whose middle already works and whose
tail leaks.** Say that when asked whether to run ads. Do not lead with creative ideas.

The highest-leverage paid work, in order:

1. Resolve the install-count discrepancy and instrument trial starts back to Meta.
2. Improve install → trial. A 21% → 30% move changes the CAC ceiling more than any bid strategy.
3. Only then buy traffic, starting with a fixed-budget probe.

## Creative — source it, don't invent it

Streeka has a large organic library with measured performance. Use it. The reel databases and
their trustworthy columns are documented in `marketing-os/measurement.md`.

- Pull top performers by **website clicks per 1,000 reach**, not reach. @streeka.cc converts
  at 243× @structuredsam's click rate on 2% of the reach; reach-ranked creative would pick
  exactly the wrong posts.
- Real footage of Sam on camera produced 18 of 19 tracked follows. AI-generated imagery has
  been ruled out on quality grounds (`state.md`). Do not propose it.
- Hold every ad to `marketing-os/context.md`: chat with SAMI, never "talk to" or "voice
  coach"; no direct Strava connection; no adaptation-is-unique claim.
- Route production through `ad-creative/` and `claude-ads/skills/ads-creative/`.

## Operating loop

Weekly, once a campaign is live and approved:

1. Re-query RevenueCat (trials, conversions, churn, MRR) and Mixpanel (install → trial).
2. Read Meta or Apple spend and delivery through the connector, read-only.
3. Read the postbacks Streeka received on its own endpoint. Reconcile against RevenueCat:
   the postback says which concept produced the install, RevenueCat says what it was worth.
4. Compare cost per trial start against the ceiling in `references/economics.md`.
5. Apply the automation rules below. Draft anything outside them; do not apply it.
6. Report to Sam in the format below.

Use the Claude Ads engine for the audit and the mutation drafting — `/ads monitor`,
`/ads optimize --draft`. Its integrations are read-only by default and its mutation gate
requires an approved plan with declared ceilings. Automation lives inside that gate, not
around it.

## Automation — what can run without asking

Sam's intent (2026-08-22) is that duds get killed and performers get pushed automatically.
Two things bound how far that can go, and neither is about permission.

**The data arrives on a 3-day lag at best**, and paid-conversion data on a 36-day lag. Nothing
can react same-day, because on the day of spend the outcome does not exist yet.

**The volume does not support per-creative decisions.** At $30/day and a plausible $5 install
cost, that is about 6 installs and 1.3 trial starts a day for the whole account. Split across
three creatives, each one produces under half a trial start a day. Telling a 20% creative from
a 30% creative at that rate takes months. Automation that kills creatives on a week of this
data will kill winners roughly as often as duds, and it will do it confidently.

So the split is: **automate the guardrails, flag the judgement calls.**

Safe to run unattended, because being wrong is cheap and recoverable:

- **Hard stop at the approved budget ceiling.** No exceptions, no top-ups.
- **Pause the account if cost per trial start exceeds $60** once at least 5 trial starts have
  landed account-wide. That is double the ceiling; no bid tweak recovers it.
- **Pause if $200 is spent with zero trial starts.** At the target rate that is six expected
  trial starts. Zero means something is broken, not unlucky.
- **Pause on delivery or policy failure**, or if postbacks stop arriving for 72 hours.

Never unattended:

- **Any budget increase.** Scaling a winner is where money is actually lost, and the evidence
  for "winner" at this volume is usually noise. Recommend it, show the numbers, let Sam decide.
- **Killing an individual creative** on postback data, until the postback data tier is
  confirmed at 2 or above. Below that the data cannot identify a single ad.
- **Changing targeting, objective, or the conversion event.** These reset learning and
  invalidate the comparison the test exists to make.

Every automated pause must write what it did and why to the campaign record, and say so in
the next report. An automated action Sam finds out about by looking at the ad account is a
failure of this system, the same way a silent publisher failure was.

## Approval gates

From `AGENTS.md`, and non-negotiable:

- Starting spend and raising a budget — **Sam approves each time.**
- An approval to plan is not an approval to publish or to spend.
- Record the gate, the ceiling, and the kill rule in the campaign file before launch.

**Standing authorisation for automated pauses** is the one carve-out, and it needs Sam to
grant it explicitly and in writing in the campaign record before launch. It covers only the
unattended rules listed above, only downward (pause, never raise), only within the approved
budget ceiling, and it is revoked by deleting the line in the campaign file. Automation that
can only spend less than approved is a guardrail. Automation that can spend more is a new
approval every time.

Draft everything. Stop at the gate. Say what is waiting on him.

## Reporting

Follow the reporting rules pinned in `marketing-os/state.md`. Lead with the recommendation
and the ask. One or two numbers, the ones that drive the decision. No internal IDs. Detail
goes in the campaign file, not the reply.

For a weekly readout, four lines is usually enough:

- Spend, trial starts, cost per trial start, against ceiling.
- What that means: continue, cut, or kill.
- What needs Sam's approval, and what happens if he does nothing.
- Where the detail lives.
