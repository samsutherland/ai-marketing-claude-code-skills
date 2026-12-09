# Streeka Marketing Operating State

**Updated:** 2026-11-24
**Owner:** Sam
**North star:** Trial starts that become paid users

This is the current operating snapshot. Update it when priorities, status, blockers, or
decision dates change. Do not store durable positioning here. All performance figures below
come from the databases described in `measurement.md` and can be re-queried.

## How to report to Sam — set 2026-08-17, applies to every session

Sam does not carry this repository in his head. Agents do. Most of this work happens at the end of
a long day on top of full-time contract work, and patience for length and jargon is thin.

- **Never use an internal ID as if it means something.** D1–D6, Line A, Part 3 Q1, 4b, Priority 0 —
  these are filing labels, not English. Say the thing: "the switch that turns the reel machine on
  for streeka.cc", not "D6". If an ID must appear, define it in the same sentence.
- **Lead with the answer and the ask.** Recommendation first, then the one or two numbers that
  drive it. Not a build-up to it.
- **Cut the analysis to what changes the decision.** Supporting detail belongs in the campaign
  file, where he can go and read it if he wants to. Do not put it in the reply.
- **Name what you need from him, plainly and up front,** with what happens if he does nothing.
- **No throat-clearing, no restating the question, no summarising what you just did at length.**

Long output is not thoroughness. It is work pushed onto the person with the least time.

## Situation

Sam started full-time contract work on 2026-08-10. Weekly marketing bandwidth is close to
zero. The operating model has to be "run an automated machine and make one decision a week",
not "run a content calendar."

The first week tested this and the machine failed it — four days of silence from 2026-08-10.
The cause was not Sam's time but an unhydrated-asset bug, fixed 2026-08-13. It has run
unattended since. The operating model is now plausible for the first time; it is not yet
proven, and 2026-09-06 is when it gets judged.

## What Is Actually Running

Two Instagram accounts publish automatically from the `ContentGenerator` repository.

**@structuredsam** — 2,660 followers (2026-08-13), 496 posts. Two content lines:

- Batches of 10–14 b-roll-and-hook trial reels. Deliberately cheap top-of-funnel chum whose
  job is to send strangers to the profile. The record through 2026-08-13 was bursts, not a
  cadence: an eight-day outage from 2026-07-25 to 2026-08-01, then nothing from 2026-08-10 to
  2026-08-13.

  **This changed on 2026-08-13 and the line is now running.** Both causes of the erratic record
  are fixed — source clips are copied to `~/.streeka-assets/` instead of being read from
  OneDrive placeholders, and the autopost preflight refuses to start unless a clip has real
  blocks on disk. It has since published unattended on 2026-08-14 and 2026-08-15 (10 growth +
  1 conversion on the 15th) with zero failures and no human involvement.

  **The machine no longer costs Sam time.** That is a genuine change to the premise behind
  Priority 0 below, not a reprieve on the reach argument, which is unaffected.
- Sam's own footage-and-voiceover content, roughly weekly, cut with `streeka-ride-reel/`.

**@streeka.cc** — 97 followers (2026-08-13), 32 posts. AI-generated images with text overlay,
plus a few AI UGC pieces that Sam has since stopped posting. `trial_reels_enabled` is `false`
because the account is below Instagram's 200-follower gate for the feature. Now publishing one
post a day from the same autopost job.

Sam's own content is produced with the `streeka-ride-reel/` skill: footage plus a spoken
debrief in, finished 1080×1920 Reel out, cut in Palmier Pro. Built and proven 2026-08-10 on the
West Head Road Race episode 2 material.

**Both accounts** carry the weekly Streeka × Pastries collaboration post. Collaborator posts
do not appear in the invited account's API media edge, so they are invisible to the metrics
pipe and can only be read through follower movement and in-app screenshots.

Neither account was represented in this operating state before 2026-08-09.

## Current Signals

Thirty days to 2026-08-08, from `account_daily`:

| Account | Reach | Profile views | Website clicks | Clicks per 1k reach |
|---|---:|---:|---:|---:|
| @structuredsam | 94,157 | 701 | 7 | 0.07 |
| @streeka.cc | 1,839 | 156 | 23 | 12.51 |

Per-post, 761 backfilled posts on @structuredsam, 2026-04-30 to 2026-08-09: 523,645 reach,
211 shares (0.04%), 368 saves (0.07%), 2,396 likes, 112 comments.

Distribution is extremely top-heavy and has a large dead tail:

- 144 posts (19%) reached **zero** accounts
- 248 posts (33%) reached under 100
- 6 posts (0.8%) produced 60,036 reach, 11% of the total

Hook template average reach ranges from 989 (Template 1, The Named Theory) down to 366
(Template 4, POV: You Find My Page) — a 2.7× spread across 761 posts. Template 7, The
Deeper Fear, has the lowest reach but the highest saves-and-shares per reach.

Other signals unchanged: AI discoverability 18/30 on 2026-07-19, up from 11/30 on
2026-05-20. Bicycling Australia review published 2026-07-13. Broad category search
visibility remains weak.

## Business Baseline — pinned 2026-08-15

From RevenueCat (project `proj1fe1358b`), AUD, recorded so the six-month review of the content
hire measures from a fixed line rather than an argument.

| Metric | Value |
|---|---:|
| Active subscriptions | 23 |
| Active trials | 9 |
| MRR | $284 |
| Revenue, last 28 days | $226 |
| New customers, last 28 days | 91 |
| Active users, last 28 days | 114 |

**Do not compute per-subscriber revenue by dividing MRR by subscriber count.** A good portion
of the existing 23 are on a **$5/month launch price**, so the blended ~$12.35 describes legacy
customers and says nothing about the next subscriber. A new subscriber at AUD $29 list nets
roughly **$23–24** after the store cut. An earlier version of this file derived a 185–190
break-even from the blended figure; that was wrong and is withdrawn.

**Working target: ~127 new subscribers ≈ $3,000/month**, which covers infrastructure plus a
$2,000 content hire with headroom. Roughly 21 net adds a month over six months. Net, so churn
counts against it.

**91 new customers in 28 days against 23 active subscriptions and 9 active trials.** The leak
is trial conversion and retention, not reach. **An onboarding change is in progress (Sam,
2026-08-15).**

**Refined 2026-08-22 from Mixpanel.** Over 30 days: 34 first opens, 28 auth started, 23 logged
in, 4 trial starts. Download to logged in loses 32%; **logged in to trial start loses 83%**.
Every recorded auth abandon is at the email step. Trial to paid is healthy at 38-45%
(RevenueCat, 2026 YTD). So the leak is narrower than "trial conversion and retention": it is
the step between logging in and starting a trial, plus 50% quarterly churn after that.

**Caveat that outranks the above.** RevenueCat reports 69 new customers in 28 days against
Mixpanel's 34 first opens. Both platforms fire `$ae_first_open` (iOS 27, Android 6, iPadOS 1),
so it is not a missing SDK. If RevenueCat's count is the true one, a large loss happens before
Mixpanel sees the user at all and the download-to-login drop is 67%, not 32%. **Sam is fixing
this, mostly on the Mixpanel side (2026-08-22).** Until it lands, treat every rate in this
section as provisional.

**Auth may be broken, not just walled (found 2026-08-22).** 13 unique users produced 52
`auth_failure` events in 30 days, against 34 who started auth. 83% of those failures are
reason `unknown` — the app cannot say why. All 9 recorded auth abandons are at the email step.
Login is the first step in the product, so this is failing on people before they see anything.
Classifying `unknown` is worth doing before the rebuild ships, or the rebuild takes credit or
blame for something it did not change.

**Sequencing decided by Sam, 2026-08-22:** onboarding ships first, tracking follows, current
metrics frozen beforehand. Baseline locked in `.streeka/onboarding-baseline-2026-08-22.md`,
with event definitions recorded so a later comparison can separate a real improvement from a
measurement change. Compare on absolute trial starts and RevenueCat-only numbers, which
neither change touches. This rate is also the input to the
paid-acquisition CAC ceiling — see `streeka-paid-ads/references/economics.md`.

This is the actual business case for the content hire, and it is not "more content": it is that
Sam's Streeka hours move off social and onto product, where the conversion problem lives. The
hire owns the top of the funnel; Sam owns what happens after it. Neither half works alone —
content into a leaking bucket wastes the spend, and a fixed bucket with no demand has nothing
to convert. Frame the role this way whenever it is discussed.

**Onboarding rebuild is LIVE — confirmed by Sam 2026-11-08** (ship date not given). Compare
against the frozen baseline in `.streeka/onboarding-baseline-2026-08-22.md` using absolute trial
starts and RevenueCat-only numbers. Mixpanel fix and AdAttributionKit status not yet confirmed.
Sam raised starting paid ads the same day; the paid-ads cost limits must be re-derived from live
data before any spend.

**RevenueCat check, 2026-11-08** (not touched by the Mixpanel fix): 28 days — 31 new customers,
17 active subscriptions (21 on 09-02), MRR $173 (was $266), 8 active trials. New trials, weekly
Jul 5 → Nov 7: 14 in 18 weeks; 4 from 61 new customers over the last 8 weeks (~7%). At ~7%
new customer → trial, the per-install ceiling is ~$2.20 against the $31 trial-start ceiling,
below typical Meta CPI. **Rebuild went live Mon 2026-11-02 or Tue 2026-11-03 (Sam).** Since
2026-11-02: 4 new customers, 0 trials (RevenueCat, UTC days) — too few to read. Re-check around
Sun 2026-11-29, once roughly 30+ post-rebuild new customers have landed.

**Mixpanel onboarding funnel is inflated (found 2026-11-11).** On build 1.2.5 the welcome-screen
event (`onboarding_stage_viewed`, screen `welcome`) fires on about every launch for existing users,
so ~17 "starters" vs 3 first opens (2–11 Nov). Do not read the Mixpanel onboarding funnel until the
fix ships. Spec: `.streeka/spec-onboarding-welcome-event-bug-2026-11-11.md`. Two people completed
the new flow 2–11 Nov. The paywall is not part of onboarding by design: it appears in week 2–3 when
the user tries SAMI (Sam, 2026-11-11), so a trial start lags onboarding by 1–3 weeks.

**Measurement fix is awaiting release — 2026-11-15.** The Phase 2 RevenueCat/Mixpanel identity,
subscription-state, and tracking-schema changes were merged in Streeka PR #270 and are included in
app version **1.2.7+33**, which is awaiting App Store and Google Play release. Code review and local
tests are complete; this is now a release-and-evidence gate, not an implementation gate. Do not use
pre-1.2.7 traffic to judge whether the join or duplicated onboarding measurement is fixed.

After 1.2.7 is live, verify ten newly observed customers by stable ID, confirm Mixpanel can segment
funnels by RevenueCat subscription state, and start a version-filtered reconciliation window using
like-for-like definitions. The previously observed same-device account-switch edge case remains
deferred and non-blocking for this release; it is not recorded as fixed. The older RevenueCat new-
customer versus Mixpanel first-open disparity also remains open until that reconciliation is done.
No autonomous recommendation should rely on a joined conversion rate before this checkpoint passes.

**1.2.7 is released — confirmed by Sam 2026-11-24. Early check, same day:**
- **Identity join works so far.** Every Mixpanel profile carrying `revenuecat_app_user_id` that was
  last seen on 1.2.7 (6, two of them Sam's) has a matching `$mixpanelDistinctId` in RevenueCat
  equal to the stable user ID. The one mismatch is a Sam test account last seen on a pre-release
  1.2.5 build (anonymous `$device:` ID). 6 of the 10 needed; re-sample as more users update.
- **Subscription state reaches Mixpanel profiles** (`free`, `trial`, `paid`, `churned`).
- **Welcome-screen inflation is reduced, not gone:** on 1.2.7, 10 users viewed the welcome screen
  (17–24 Nov) against ~3 RevenueCat new customers, so existing users updating still enter the
  onboarding count. Keep the Mixpanel onboarding funnel off-limits.
- **First-open gap persists:** Mixpanel recorded one `$ae_first_open` (a stage build) since 15 Nov
  while RevenueCat recorded ~20 new customers. 13 of those land on 15 Nov, the release/testing
  day; unexplained, do not read it as demand.
- **RevenueCat, 28 days to 24 Nov:** 48 new customers, 18 active subscriptions, MRR $193, 7 active
  trials. **Zero new trials 2–24 Nov** from ~33 new customers. Small numbers; the 29 Nov re-check
  stands.

**Apple Ads probe approved — Sam, 2026-11-24.** First paid channel: App Store search, Australia,
$600 AUD cap at $20/day, start as soon as built. Readout is RevenueCat's Apple Ads attribution
(in 1.2.7), not AdAttributionKit, because trials start in week 2–3. Account created 2026-11-24;
**Apple's organisation review cleared 2026-11-27. Spend on hold until the next release + refreshed listing (Sam, 2026-11-28).** Build and start the campaign at the approved caps once
Sam says it has cleared. Browser access for the build: Aside installed 2026-11-24, CLI not yet set up. Record: `campaigns/2026-11-24-apple-ads-probe.md`.

**ChatGPT Ads probe submitted — Sam, 2026-11-24.** Second paid channel, running alongside Apple
Ads: A$500 own spend (by 8 Dec) plus OpenAI's A$500 credit, Australia, iOS only, A$50/day,
clicks to the App Store campaign link `ct=OpenAI`. **PAUSED 2026-11-28:** A$183 bought ~3 installs at most; clicks reach the App Store page but don't install. Credit given up. Restart after the next release + new listing. Readout is installs
from that link in App Store Connect; trials can't be credited per person. Record:
`campaigns/2026-11-24-chatgpt-ads-probe.md`.

**Peaks countdown (Meta) approved — Sam, 2026-11-28.** Event-timed ads, ~A$250, cyclists 30–55 VIC/NSW, "{N} weeks til Peaks. We'll get you to the start line ready. The finish is yours." Ads → `streeka.com/peaks` → App Store (`ct=meta_peaks`). Launch with the next release (~mid-Dec). If it works, the format repeats for each big event at its ~12-week mark. Record: `campaigns/2026-11-28-peaks-countdown-meta.md`.

## The 2026-08-10 → 08-13 Outage Was a Clean Natural Experiment

Four consecutive days with zero posts on @structuredsam, bracketed by normal publishing.
From `account_daily`:

| Date | Posts | Reach | Profile views | Website clicks |
|---|---:|---:|---:|---:|
| 2026-08-08 | 12 | 11,310 | 57 | 1 |
| 2026-08-09 | 12 | 4,075 | 25 | 0 |
| 2026-08-10 | 0 | 689 | 17 | 0 |
| 2026-08-11 | 0 | 731 | 31 | 0 |
| 2026-08-12 | 0 | 728 | 11 | 0 |
| 2026-08-13 | 0 | 2,464 | 25 | 0 |
| 2026-08-14 | 0 | 2,033 | 12 | 0 |

Reach tracks publishing with roughly a one-day lag and a floor around 700/day. This confirms
the 2026-08-12 learning rather than adding to it. **Website clicks were zero on eight of the
last nine days**, publishing or not.

## Follower Movement — first six days of real data

The only metric that can judge the trial-reel machine. Too short to conclude from; recorded
so the trend has a starting point.

| Account | 2026-08-08 | 2026-08-13 | 2026-08-16 | 2026-08-22 | Net to 08-22 |
|---|---:|---:|---:|---:|---:|
| @structuredsam | 2,663 | 2,660 | 2,671 | **2,688** | **+25** |
| @streeka.cc | 95 | 97 | 97 | **99** | **+4** |

**Updated 2026-08-17.** The two accounts have now separated, and the split is the most interesting
thing in the data.

**@structuredsam turned up.** It was −3 to 2026-08-13, then **+11 in the three days after the
machine resumed** (2,660 → 2,671 across reach of 6,095, 6,548 and 2,871). That is the first
positive signal the trial-reel machine has ever produced on its own primary metric, and it points
the opposite way to the @streeka.cc recommendation in Priority 1. **Three days is not a result** —
but it is the reason Priority 3 stays open and D6 is cancelled rather than killed outright.

**@streeka.cc did not.** Flat at 97 across the same four days of daily publishing. Same machine,
same window, opposite outcome — which is consistent with the account-level difference rather than
with the content working or not working in general.

Do not over-read either. Revisit at 2–3 weeks per Priority 3; first usable trend around 2026-08-23.

**Updated 2026-08-23 — the two weeks are in, and the machine passes.** @structuredsam went
**2,660 → 2,688 in the nine days from the restart, +28, about +3.1/day**, against **−3 in the
five days before it**. The rise is near-monotone across the whole window (2,660, 2,669, 2,671,
2,673, 2,675, 2,678, 2,678, 2,677, 2,688), so it is not one lucky post. This is the evidence
Priority 3 was waiting for and it arrives two weeks ahead of the 2026-09-06 date.

**What it does and does not overturn.** It overturns "the machine's yield is unproven" — on its
own primary metric, followers, it works. It does **not** overturn the click finding: website
clicks were 1 across the same nine days on 6,000-plus reach a day. The machine buys followers,
not visits. Judge it on that and nothing else.

**Caveat:** correlational. The weekly Pastries collab ran through both windows, so it is not a
clean control, but nothing else changed at the restart. @streeka.cc, same machine, same window,
went +2 — which continues to point at an account-level difference rather than at the content.

## Per-Post Follows — @streeka.cc, three months to 2026-08-09

From Instagram's in-app Content view, supplied by Sam on 2026-08-09. The API withdrew
per-post follows in April; the app still shows them. **Screenshot this monthly — it is the
only per-post follow data available anywhere.**

| Post | Type | Follows |
|---|---|---:|
| "Bowral won't be decided on this hill" | Sam to camera | 9 |
| Streeka × Pastries, night ride | Collab, real footage | 6 |
| Streeka × Pastries, Road to Bowral Week 2 | Sam to camera | 3 |
| "the catch-up trap…" | AI image + text overlay | 1 |
| Eight further AI image + overlay reels | AI image + text overlay | 0 |

**18 of 19 follows came from real footage of real people.** The entire AI-image library
produced one follow across nine posts.

This is small-sample and one account, but the split is not marginal and it agrees with the
engagement data on @structuredsam, where Sam's own posts out-share sixty automated ones.

## Open Questions Worth More Than Any Content Decision

1. **Do profile views become followers?** The chum's job is follows. Per-post follows have
   been unavailable from the API since 2026-04-16, so the only way to answer this is daily
   account-level follower tracking, which begins now and has no history. Until several
   weeks accumulate, the machine's actual yield is unknown.
2. **Why do a third of posts get no distribution?** The dead rate is spread evenly across
   templates (11–25%) and across publishing days, which points at volume throttling rather
   than bad hooks. Worth one investigation, not a rewrite.
3. **Is @structuredsam's reach reaching cyclists who want a coach?** 94,157 reach produced
   7 website clicks. @streeka.cc produced 23 from 2% of the reach.

## Active Priorities

0. **Decide the sustainable cadence. STILL OPEN — the premise changed on 2026-08-13.**

   The 2026-08-09 recommendation was "leave the machine off, ship one ride reel a week." It
   rested on two claims. One still holds and one does not.

   - **Still true:** the machine's output has no measured downstream effect. 94,472 reach
     produced 5 website clicks in 30 days, one hand-made post out-engages a twelve-post batch,
     and real footage produced 18 of 19 tracked follows.
   - **No longer true:** that running it costs Sam scarce hours. The OneDrive and preflight
     fixes removed the human dependency, and it has now published unattended for two days.

   So this is no longer "feed the machine *or* make a ride reel" — it can be both, and the
   machine's cost is close to zero. What has not changed is that its *yield* is unproven, and
   Priority 3 is still the thing that settles it.

   **Recommendation: leave it running until the follower data arrives.** It is free, and
   turning it off destroys the only dataset that can answer whether it works. Judge it on
   2026-09-06, on followers.

   **Sam has not yet made this call.** Do not treat the machine as strategically endorsed —
   only as running and cheap. See `learnings.md`, 2026-08-12.

1. **@streeka.cc-to-200 — STOP recommended 2026-08-17, awaiting Sam's decision.** Reviewed against
   fresh data in `campaigns/2026-08-09-streeka-cc-to-200.md`. Followers are 97 on 2026-08-16, +2 in
   eight days and **flat for the four days since daily publishing resumed**, against the 5.2/day
   needed to make 2026-09-06. At the observed rate the gate is crossed around October 2027.

   The reclassification: 200 is a real gate, but what it unlocks is the b-roll-and-hook line, which
   produced **4 website clicks from 86,686 reach** on @structuredsam over the same 30 days, while
   @streeka.cc produced **22 from 1,963** — 243× the click rate on 2% of the reach. Crossing the gate
   would import the low-intent account's characteristics onto the high-intent one. **Treat
   @streeka.cc as a conversion surface, not a growth surface; primary metric becomes website clicks
   per 1,000 reach.** See `learnings.md`, 2026-08-17.

   **Both decisions made by Sam, 2026-08-17. Campaign CLOSED and the pause is LIVE.**

   - **The switch that turns the reel machine on for streeka.cc stays off** regardless of follower
     count. Not deferred to 200 — cancelled. Only the 2026-09-06 review of the machine on
     @structuredsam could ever reopen it.
   - **The daily AI-image post on @streeka.cc is paused for 14 days**, ending 2026-08-31. The
     weekly Pastries collab and Sam-to-camera continue. @structuredsam is unaffected and still
     publishes every morning.

   **How to undo it:** `rm ~/.streeka-cc-PAUSE`. That is the whole mechanism — a file whose presence
   makes the 07:00 job skip @streeka.cc. It takes effect the next morning and needs no code change.
   While it exists the daily status reads `N growth, 0 conversion`, so the pause is visible in the
   machine check rather than looking like a failure.

   **What the test decides on 2026-08-31.** If website clicks recover toward the pre-08-08 rate of
   roughly one a day, publishing was suppressing conversion and the line stays off for good. If
   clicks stay near zero, publishing is merely neutral and can resume as feed-filler. Evidence:
   quiet days converted reach to profile views 29× better than posting days, and clicks fell from
   21 in the 21 days to 08-07 to 1 in the 9 days since — on *higher* daily reach. Correlational and
   small-n, which is exactly why it is a cheap test and not already a conclusion.

   **The test cannot answer its question — found 2026-08-23, six days in.** Clicks are 0 across
   08-17 to 08-22, but **reach collapsed with them: 66 over six days, against 1,164 over the 21
   days to 08-07** — from ~55/day to ~11/day, because nothing is publishing. At the pre-pause rate
   of 21 clicks per 1,164 reach, 66 reach predicts **about one click**. Observing zero is exactly
   what both hypotheses predict, so the result has no power to separate them and will not gain any
   by 2026-08-31. Pausing removed the reach along with the posts, and you cannot convert reach you
   do not have.

   One thing did move in the expected direction: **profile views per reach ran 38% during the pause
   (25 from 66) against 9% before it (109 from 1,164)**. On single- and double-digit counts that is
   suggestive, not evidence.

   **DONE 2026-08-23 — Sam's call, taken.** The pause test is abandoned rather than run out, and the
   slot restarts with carousels instead of AI images. **Carousel 1 is live:**
   https://www.instagram.com/p/DcXkLhVIJe2/ — the account's first. New primary metric for
   @streeka.cc is **website clicks per 1,000 reach**, against the pre-pause 18.

   **`~/.streeka-cc-PAUSE` stays in place, on purpose.** It gates the *AI-image* queue in
   `autopost.sh`, and deleting it would bring those posts back — the opposite of the decision.
   Carousels do not run through that path.

   **Updated 2026-08-25 — carousel 2 is live and publishing is now automated.**
   https://www.instagram.com/p/Dcdhmn1mFML/. Sam asked for both halves of the slot to run without
   him, so the carousel engine was built at
   `ContentGenerator/.claude/skills/carousel-engine/`: `com.streeka.carousel` publishes one queued
   carousel Mon/Wed/Fri at 09:00 with no agent in the loop, and is **armed**. A weekly build job
   that refills the queue is written but **not armed** — installing a script that starts an
   unattended Claude run is Sam's call, not an agent's.

   **Updated 2026-08-26 — supply refilled, slot is self-running.** Carousel 3 published itself on
   Wednesday morning (https://www.instagram.com/p/DcexM5okxDM/), the first post here with no agent
   in the loop. Six more were then built and queued, spending symptoms 2, 21, 12, 13, 25 and 17 —
   two reach, two authority, two conversion. That is a fortnight of cover, and 21 of the 30 banked
   symptoms remain.

   **Still needs Sam, and it is two commands.** Arming the weekly build job requires installing a
   script that starts an unattended Claude run; an agent is not permitted to install that, so it
   sits uninstalled until Sam runs the two lines. Until he does, publishing keeps running but the
   queue does not refill on its own — it next runs dry around 2026-09-09.
2. Follower history is now accumulating. `com.streeka.metrics` was installed on 2026-08-09 and
   runs daily across both accounts. **Rescheduled 09:30 → 11:00 on 2026-08-15:** Instagram does
   not publish the previous day's account data until after ~10:00 AEST, so every 09:30 run
   logged "All pulls completed cleanly" while silently returning nothing newer than two days
   old. No data was lost — the puller re-reads a 7-day window — but the database was
   permanently a day staler than it needed to be. First usable follower trend: around
   2026-08-23.
3. ~~Answer whether the trial-reel machine produces followers, once two to three weeks of
   follower data exist.~~ **ANSWERED 2026-08-23: yes. +28 followers in the nine days since the
   restart against −3 in the five before.** See the follower section above. This closes the
   question Priority 0 and the 2026-09-06 review both hung on. The machine stays on. Do not judge
   trial reels on shares, saves, or website clicks — that is not their job, and on clicks they
   remain dead (1 in nine days on ~6,000 daily reach).
4. Retire or rebuild the weakest hook templates once follower data can confirm the reach
   ranking.
5. Keep the AEO surface improving: recrawls, buyer guide, Australian events.

## Superseded on 2026-08-09

- ~~**"Shipping is the constraint" (learning, 2026-07-07)** is no longer true for volume.~~
  **Withdrawn 2026-08-12.** The claim rested on "roughly 12 posts a day publish without human
  involvement", which the publishing record disproved: the machine needed a human to generate
  each batch, and it went silent from 2026-08-09.

  **Partially reinstated 2026-08-15.** The 2026-08-13 fixes removed the human dependency, and
  the line has published unattended since. Shipping is no longer the constraint *for the
  automated volume line* — but it remains the constraint for the format that actually acquires
  followers, which is Sam on camera and still entirely hand-made. Do not read "the machine is
  running" as "shipping is solved." Those are different content lines with different jobs.
- **The UGC Reels Checkpoint** described in the previous state file assumed the streeka.cc
  batch had not published. It had: 30 posts since 2026-07-07. The checkpoint as written is
  obsolete and is replaced by the campaign record.
- **The 2026-07-20 counter-positioning campaign** is closed as unmeasurable. See below.
- Sam has ruled out the AI UGC batch on quality grounds and the Bicycling Australia visual
  asset pack on the grounds that a previous attempt looked poor.

## Campaign: You're not a pro. That's the point.

D1 published 2026-07-22 by hand and therefore never entered the reels database. Twelve
trial reels published the same day. Account-level data for 2026-07-22 (7,466 reach, 43
profile views) cannot be separated between them.

**The seven-day review due 2026-07-29 cannot be completed.** The data to complete it does
not exist and cannot be recovered. Close the campaign as unmeasurable rather than inventing
a result. D2 and D3 are cancelled at Sam's direction. D4 through D8 were never published.

## Content Hire — CLOSED 2026-08-25

141 SEEK applications plus direct approaches. Reviewed in
`.streeka/new-candidates-review-2026-08-14.md` against
`.streeka/role-spec-content-engine-2026-08-04.md` as amended 2026-08-09.

- **Cleo Dampies — closed, thread ended 2026-08-15.** Trial submitted and paid, not progressing
  on the video side. She replied graciously to the close-out. No further action.
- **Tim Reyes — rate gate PASSED 2026-08-15. Accepted AUD $2,000/month.** Strongest of 141 and
  the only applicant who has run the founder-films-marketer-multiplies model, at 30–50
  assets/week against the 14 needed.

  His reply volunteered three things unprompted and against his own interest: the Simply Earth
  flywheel took over a month of trial and error to tune with the founder; he has never owned
  email directly; and the paid-heavy portfolio sits on organic work underneath. That instinct
  — surfacing a problem before being asked — is the "best single signal" the trial brief was
  written to detect.

  He asked two questions, answered in `.streeka/email-draft-tim-reyes-reply-2026-08-15.md`:
  whether $2,000 is fixed, and whether 14 videos means total or per account. **It is 14 total,
  7 per account** (`role-spec-content-engine-2026-08-04.md:30`). **Reply SENT — confirmed by Sam
  2026-08-16.** The six-month/~127-subscriber review and the 10%-above-$284
  revenue-share shape are now out in writing and binding.

  **TRIAL SUBMITTED 2026-08-17.** Three files in `~/Downloads`:
  `Streeka_Trial_Task_Submission.pdf`, `Streeka_Research_Process_Tim_Reyes.pdf`,
  `Streeka_TheSignalToShift_roughcut_v4.mp4` (1080×1920, 30fps, 20s — technically correct and
  inside the 15–30s spec; hook, cut and captions not assessed, they need Sam's eyes).

  **Deliverable 4b is absent, and it is not his fault. RESOLVED 2026-08-17: Tim was never sent it.**
  Sam sent his own version of the rate-and-trial email, and that PART B predates the 2026-08-09
  addition of 4b. Tim answered the brief he received, in full. Do not score him down for it.

  **Sam's call, 2026-08-17: take Tim to interview and cover 4b in the conversation.** The written
  add-on is **cancelled — do not send** `.streeka/email-draft-tim-reyes-4b-addon-2026-08-17.md`.
  **Interview booked, confirmed by Sam 2026-08-17** (Thu 20 or Fri 21 Aug — record the exact slot
  here). Invite sent: `.streeka/email-draft-tim-reyes-interview-invite-2026-08-17.md`. He is in Antipolo, Rizal — AEST − 2, same as the
  others. Questions: `.streeka/interview-guide-tim-reyes-2026-08-17.md`, which reuses Parts 1, 2 and
  5 of the shared guide unchanged so all three scorecards compare directly.

  **Consequence to hold in mind:** Hazel's 4b is written and Tim's is spoken, so those two are no
  longer strictly like-for-like. Live is the harder test — a written answer can be researched for an
  hour and the shaky-footage follow-up cannot be — and by Thursday Sam will have heard the same
  question answered live three times, which is the more useful comparison. But do not present the
  two as an equal trial when writing up the decision.

  **A criticism raised and withdrawn, recorded so it is not re-derived:** his week's plan puts Sam
  on camera in nearly every @streeka.cc slot. That is not a misread of Line A — PART B tells
  candidates "I set the strategy and I'm the person on camera", and nothing outside 4b tells them
  the brand account's talent is real club riders. He did what was asked.

  **Strengths, and they are real.** The research doc builds three bottom-of-funnel personas from
  Reddit (r/TrainerRoad, r/cycling, r/velo, r/triathlon) with real quotes — independently reaching
  the same source and substantially the same findings as the existing Reddit voice research.
  Concludes every high-intent buyer "has already been burned by something", which is the confidence
  positioning arrived at from the outside. Used the real business numbers. Absorbed Sam's
  2026-08-15 correction that the talking-head block is the constraint, not footage volume.
  Volunteered a flaw in his own plan unprompted for the third time (Sunday engagement prompt is
  premature at 23 subscribers, with a stated fallback). Reporting stop-rule is specific: two
  consecutive weeks under account average on engagement rate — "one bad week is data, two is a
  pattern, three is stubbornness."

  **Precision slips:** claims educational content beats intrigue "8:1 in Sam's own data", but 8:1 is
  his 193K post over his 23.5K post and he classified the latter as relatable, not intrigue; the
  ratio he actually shows is ~1000:1. Both scripts are written at 25–35s; the submitted reel is 20s.

  **Open gaps:** no email ownership (the ~10 h/week bucket, and Kristine's distinguishing
  strength); no demonstrated volunteer-creator sourcing, which is the riskiest part of Line A;
  overlapping roles unexplained.
- **Hazel Grace Balondo — trial brief SENT, confirmed by Sam 2026-08-16. No response yet.**
  Only applicant who has professionally done creator sourcing and screening (Creator Operations,
  CapCut). That is the ×3-weighted capability the Line A pivot rests on, and the one thing Tim
  cannot evidence. **Deliverable 4b read side by side is the entire point** — she is a head-to-head
  on Line A, not a replacement for Tim. Sent copy:
  `.streeka/email-draft-hazel-balondo-trial-2026-08-15.md`. Do not name the AUD $2,000 budget to
  her; ask her rate. Concerns, for interview only: a pattern of ~8-month tenures, and CapCut
  Creator Ops was part-time.

  **Her brief gives five days, so her 4b lands Thursday 20 or Friday 21 August — after both
  interviews.** That is the sequencing constraint on the whole hire, see below.
- **Kristine Delgado and Kevin Ramos — interviews confirmed 2026-08-16, keep them.** Each is half
  the spec. Kristine specifically covers the email gap Tim just disclosed. Run
  `.streeka/interview-guide-2026-08-12.md`; fill the scorecard during each call.

  **ALL THREE INTERVIEWS ARE BOOKED — confirmed by Sam 2026-08-17.** Kevin, Kristine and Tim are
  each scheduled and no scheduling action remains. The earlier "invite not sent" and "time
  unresolved" notes are resolved and withdrawn. Scorecards are built and use identical weights
  across all three (`interview-guide-2026-08-12.md`, `interview-guide-tim-reyes-2026-08-17.md`).

  - **Kevin Ramos — Tuesday 18 August.** Booked.
  - **Kristine Delgado — MOVED to Friday 21 August**, same time. She asked on 2026-08-19 to
    reschedule (errands + heavy rain in the Philippines, and she needs her laptop for a
    presentation she has prepared). Sam offered Friday; she accepted. Tim now runs Thursday 20,
    so the order is Kevin → Tim → Kristine, and she goes last with the most preparation time.

    **Part 1 is contaminated for her — the guardrail here was incomplete and did not hold.**
    The rule set on 2026-08-16 was "answer freely on the business, but do not preview Part 3 Q1 or
    the shaky-footage follow-up." It never protected Part 1, and Part 1 *is* a business question.
    She sent seven pre-call questions on 2026-08-18 and Sam answered them the same day. Two answers
    hand her the cold-start test:
    - *"Do you have a community or group of riders we could approach?"* → "I could create a list of
      friendly faces we could reach out to on a personal basis." **That restores the warm-
      introduction channel the 2026-08-15 amendment explicitly withdrew.**
    - *"Would you be open to incentivising riders — free subs, payment, perks?"* → "yep, free subs
      is easy to do." That is one of the guide's own good-answer markers, handed over.
    Also disclosed: a sizeable unedited footage library, and one or two users who would go on
    camera. Asking her the amended Part 1 verbatim on Friday would contradict Sam's own email.

    **Fix before Friday:** email her to withdraw the friendly-faces answer explicitly — the club
    relationships are commercial and Sam decided on 2026-08-15 not to use them. Send it before she
    finishes the presentation, not on the call, or the deck is built on a false premise and the
    test is wasted rather than run.

    **Her seven questions are themselves scoreable evidence** and they are good: unprompted,
    operational, and two of them (incentives, rider demographics) anticipate the guide's markers.
    Sam invited a challenge in his reply — "35-50 YO men, but I'm open to being challenged on that."
    Whether she takes it is a live read on the willingness-to-disagree row (×2), which was never
    asked of Kevin.

    **The presentation is a clock risk.** Kevin's ran 51 minutes and still lost two questions. Take
    her deck last, or ask her to send it beforehand, so the seven comparable rows get asked first.

  **The dates in `.streeka/email-draft-interview-invites-kristine-kevin-2026-08-15.md` were wrong**
  — 2026-08-15 was a Saturday, so the offered "Tuesday 19 / Wednesday 20 / Thursday 21 Aug" each
  paired a weekday with the wrong date. Both threads inherited the error. Always state weekday +
  date + both timezones in candidate scheduling mail.

  **Same-day comparison is lost** — they are 24 hours apart. Not worth reopening Kevin's confirmed
  booking. Apply the guide's fallback instead: score during each call, and discuss neither with
  anyone until both are done.

**Sequencing rule — set 2026-08-16, before any of it happens.** All four candidates are now in
flight at once, and they resolve in the wrong order: the two fallbacks are interviewed Tue 18 and
Wed 19, while Hazel's trial does not land until Thu 20/Fri 21. **Tim submitted 2026-08-17 — but
without a 4b, so the head-to-head the sequencing rule exists to protect has not happened yet.**
**Do not make the hire on Wednesday night.** Fill both scorecards during the calls, seal
them, and reopen them only once Hazel's deliverable 4b is in hand. The failure mode is specific and
likely: two good conversations produce a warm decision on Wednesday, and the only candidate with
professional creator-sourcing experience is never actually read.

**If a frontrunner goes quiet.** Tim delivered 2026-08-17, so this now applies to Hazel only. Line
is **Fri 21 August** — if she has not responded by then, that is data about responsiveness in a
remote role, not a reason to keep waiting. Decide on whoever has actually delivered.

**ALL THREE CANDIDATES EMAILED AND THE PROCESS IS CLOSED — Sam sent 2026-08-25.** Kevin, Kristine
and Tim each received a release, not a hold: *pausing the hire for the foreseeable future, I may
reach out if things change, best of luck with your search.* Tim's additionally stated that the
August rate and terms are not sitting open and any future conversation starts from scratch. Sent
copy is in `.streeka/email-draft-hire-pause-2026-08-23.md`.

**Treat all three as unavailable.** They have been released and will take other work. If the role
reopens, it is a new search — do not reopen a scorecard and do not assume anyone is still there.
The three graded interviews keep their value as a record of what the role needs, not as a live
shortlist.

**No further action on the hire.** Nothing is pending, nothing is owed, nobody is waiting. The five
follow-up questions are cancelled, not deferred.

**Everything below this line is the history of a closed process.** It is kept because the scorecards
and the role spec are the best existing statement of what the job actually is, and because the
reason it closed matters more than the process did.

---

**Paused by Sam 2026-08-23, closed 2026-08-25.** No decision on any candidate. Sam's reasoning, in his words:
he is *"not sure what I actually want, and not sure that I'm buying something I couldn't achieve
with some prompt engineering and spending 5% of the cost on credits."* He is thinking it over
today and will email the candidates **at the start of the week beginning 2026-08-24**.

**What this pauses:** the five follow-up questions are not to be sent, and no scorecard is to be
reopened, until Sam has decided what the role is for. **What it does not pause:** the courtesy
email to the three who interviewed. **Drafted in `.streeka/email-draft-hire-pause-2026-08-23.md`,
rewritten 2026-08-25 around Sam's own wording.** Three separate emails, all to go the same day.
Hazel gets nothing; she never delivered.

**The emails release the candidates rather than holding them.** Sam's wording — *pausing the hire
for the foreseeable future, I may reach out if things change* — replaces the earlier drafts' 5
September come-back date. Stated reason, and it is evidenced: **content is not the constraint.**
The funnel loses 83% between logging in and starting a trial while the reel machine adds followers
and no clicks. **Consequence to hold: this is a close, not a hold.** All three will take other
work. If the role reopens, treat it as starting over rather than assuming any of them are
available.

**Trial payments — RESOLVED, Sam confirmed 2026-08-25: all three were paid.** Recorded because the
repository held no evidence of it and the question was raised on 2026-08-23 off the back of that
gap. Nothing is outstanding to Kevin, Kristine or Tim, and the pause emails are clear to send.
Log candidate payments here when they happen; the absence of a record cost a round-trip.

**The question he is actually asking is not "which candidate".** It is whether the job is a person
or a pipeline, and that is a different decision with a different answer. Recorded here so the
process does not silently restart on the old premise.

**THE HAZEL LINE PASSED. Checked 2026-08-23: no response from Hazel, no deliverable 4b, nothing in
`.streeka/` since the brief was sent on 2026-08-16.** Seven days of silence on a five-day brief.
The rule fires as written — that is the read on remote responsiveness, and the decision proceeds
on the three who delivered. **The sequencing rule that blocked the hire is therefore spent**, and
so is the "read Hazel's 4b before anything else" rule carried forward from Tim's and Kristine's
grades. Sourcing is settled between the three who turned up, and on that row Kristine scored 4/5
against Kevin's 3 and Tim's 2.

**All three interviews are done and graded.** Kevin 2026-08-18, Tim 2026-08-20, Kristine
2026-08-21. On the five rows every candidate was actually asked: **Kristine 33.5/55 (61%), Kevin
27/55 (49%), Tim 22.5/55 (41%).**

**The scorecard leader is not the obvious hire, and the grade says so.** Kristine won on a deck she
prepared in advance and lost every row that touches production — no editing in her Tuesday, no
number for videos personally cut last month, one sentence of reasoning behind the reel she
delivered. The tiebreak Sam set before starting was *"you can write emails and read a report; you
cannot cut fourteen videos a week."* That points away from her.

**Five short follow-ups would close it, and they are the whole remaining blocker.** Listed at the
end of `.streeka/interview-grade-kristine-delgado-2026-08-21.md`: the calendar clip and a
videos-cut-last-month number to Kristine, the seniority/retention question to Kristine, two
questions to Tim (which script underperforms, what he shipped last week in finished pieces), and
Kevin's checklist-cut retest. **Sam's call: send them, or decide on what is already in hand.**

**Commitments made to Tim in the reply — SENT 2026-08-16, they now bind:** rate fixed
for **six months**, then a review against **~127 new subscribers / ~$3,000 MRR**. Three months
was dropped as too early to have moved anything. Per-content attribution still does not exist
(see `measurement.md`), but from a base of 23 subscribers aggregate growth is attributable in
practice, which is the honest measure and is what the draft uses.

**Revenue share, agreed shape 2026-08-15:** 10% of net new revenue **above today's $284
baseline** — nothing on the existing 23, a cut of everything added. ~$272/month at the $3,000
target. The email names the shape and defers the detail until after the trial, deliberately:
enough to motivate, not a signed commitment to someone who hasn't been tested yet.

Design decisions worth preserving: above *baseline* not above break-even (the latter pays ~$70
at target); **no cap** — bound it in time (10% for 12 months, then renegotiate) so it never
becomes a ceiling; pay on **cash actually received**, monthly in arrears, not on MRR ($284 MRR
vs $226 actually received); and **freeze the $284 baseline in writing, dated 2026-08-15**.

**What six months is actually for.** The 127-subscriber target is not a profit target — at
$3,000 MRR against ~$2,572 of cost it is barely positive. It buys a machine that pays for
itself. That is the point: six months to a foundation that stands on its own, and build from
there. Do not let this target be judged as a revenue goal or restated as one.

**Sam's remaining prerequisite before anyone starts:** bank 2–3 weeks of footage and put the
weekly filming block in the calendar as a recurring commitment. The WhatsApp-introduction
prerequisite is withdrawn — see below.

**Rider sourcing is now cold-start (Sam, 2026-08-15).** The WhatsApp groups are ruled out as a
recruiting channel: wrong ask, wrong people. There is no warm-introduction route. The hire owns
finding one — Instagram followers and engaged viewers are the obvious first place, but the
method is unsolved. This makes Line A materially harder than
`role-spec-content-engine-2026-08-04.md` originally assumed (amended there), and it promotes
**deliverable 4b to the most load-bearing item in any trial submission.**

**Filming supply is larger than the spec assumed (Sam, 2026-08-15):** the weekly talking-head
block, plus **ride footage 3–5×/week**, plus voiceovers on request. The talking-head session is
the scarce input; b-roll is close to continuous.

Streeka's hiring inbox is Microsoft 365. Claude cannot read or send from it, and cannot see
replies. All candidate email is drafted here and sent by Sam, who must paste replies back in.

## Open Approval Gates

- Any paid spend on @streeka.cc, including the D5 test in the new campaign
- Enabling `trial_reels_enabled` for streeka_cc
- Public publishing or scheduling
- Public positioning or pricing changes
- Production website deployment

## Paused or Superseded

- The Bowral Meta test was paused by Sam on 2026-07-17.
- Removing the Sydney/Australia association is superseded; lean into Australian provenance.
- "Adaptive training" is retired as a lead differentiator.

## Week Review — 2026-08-23 to 2026-08-29, measured 2026-08-30

All four machines ran clean for seven days with zero human hours: autopost (63 growth reels),
carousels (two published, Wed and Fri), the blog drafter (two posts drafted to PR), and the
metrics puller. No failures, no interventions. That was the thing being tested and it passed.

**The output metrics went up and the business metrics went down.**

| | This week | Week before |
|---|---:|---:|
| @structuredsam reach | 38,201 | 35,243 |
| @structuredsam followers | +31 | +17 |
| @structuredsam website clicks | **1** | 2 |
| @streeka.cc reach | 117 | 76 |
| @streeka.cc website clicks | 4 | 1 |
| App first opens (Mixpanel) | **5** | 8 |
| Trial starts (`paywall_converted`) | **0** | 2 |

**RevenueCat, against the 2026-08-15 pinned baseline** (AUD, 28-day windows): active subscriptions
**23 → 21**, MRR **$284 → $266**, new customers **91 → 65**, active users **114 → 87**. Revenue in
the last 28 days is $478 against $226, which is a single larger purchase in the window and is not a
trend.

**The top of the funnel is now also shrinking, which the 2026-08-25 posture did not anticipate.**
That posture — keep the machines running, the constraint is login-to-trial, stay out of the way —
assumed installs were steady and only conversion leaked. Weekly first opens have run 14, 15, 7, 12,
4, 8, **5**. Trial starts 3, 2, 1, 4, 2, 2, **0**. The leak below login is still real, but there is
now less arriving above it. Do not treat the onboarding rebuild as the only thing that matters.

**The follower finding of 2026-08-23 needs a downstream qualifier.** Three consecutive weeks of the
machine running have produced +76 followers and **4 website clicks total**. Followers still rise
monotonically, so the 2026-08-23 conclusion stands on its own terms. But followers have now had
three weeks to become visits and have not. Do not count follower growth as progress toward trials
until something connects the two.

**@streeka.cc carousels: the one positive conversion signal.** 4 clicks on 117 reach is **34 per
1,000**, against 7.4 per 1,000 over 07-31 to 08-16 on AI images. Four clicks is not a result — but
it is the right direction on the metric set for this account on 2026-08-23, and carousel reach
(~17/day) is a tenth of what the AI-image reels pulled. Rate up, volume down. Revisit at 8 posts.

## The hand-made line is measurable for the first time — 2026-08-30

`pull_metrics.py` now lists the account's media before deciding what to update, so
everything Sam published by hand is in the database. **906 posts entered @structuredsam's
table on the first run** (its whole history back to 2014) and 12 entered @streeka.cc's,
including the carousels, which had never been measured at all. They carry `mode='manual'`.

**Since 2026-04-30, per post, Sam's own content beats the machine on every engagement
measure:**

| | Posts | Median reach | Shares/post | Saves/post |
|---|---:|---:|---:|---:|
| Sam, by hand | 32 | **1,033** | **3.47** | **2.97** |
| The machine | 911 | 245 | 0.26 | 0.48 |

**The single viral post is excluded above and has to be named.** "Strava just made a big
move" (2026-06-09) took **161,677 reach and 3,280 shares on its own** — 79% of the hand
line's total reach and 97% of its shares. Include it and the gap looks 9×; it is a
news-jacking result, not a repeatable cadence, and quoting the inclusive figure would be
dishonest. The 4× median and 13× share rate above survive its removal and are the real
finding.

**This does not overturn the 2026-08-23 follower finding, and the check matters.** The
+28 came over 2026-08-14 to 08-23, and only two hand posts fall in that window, both at
the very end (08-22, 08-23). The rise from 08-14 to 08-21 happened on machine-only
publishing. The follower claim stands.

**What it does change is where the next hour goes.** One hand-made post out-shares the
machine's entire week. 33 posts have produced more likes than 911. The machine is a cheap
reach floor and should keep running; it is not the thing that earns attention.

**Built and waiting on Sam — nothing else in the system is blocked:**

- **Three blog posts drafted, sitting as unmerged PRs** on `streeka-site`: #1 FTP without a test
  (2026-08-22), #2 what a free AI cycling coach gets you (2026-08-25), #3 what an AI cycling coach
  costs (2026-08-27). Build passes on all three. These are the only assets aimed at people already
  searching for the product. Nothing reaches the site until Sam merges.
- ~~Three finished reels not published.~~ **Wrong — Sam confirmed 2026-08-30 that all three are
  live.** The claim came from the `**Status:**` lines in the draft files, which still read
  "not published" because nobody edits them after posting. **Hand-published content has no
  machine-readable publication record anywhere.** `pull_metrics.py` takes its media IDs from the
  local `reels` table and never enumerates the account's media edge
  (`instagram-metrics/scripts/pull_metrics.py:189`), so anything published by hand is invisible to
  the metrics pipe *and* to the repository. Two separate blind spots with the same cause. Until one
  is fixed, **do not infer publication status from a draft file's status line.**
- ~~The weekly carousel build job does not exist.~~ **Written and proven 2026-08-30.**
  `scripts/carousel_build.sh`, `scripts/queue_add.py` and
  `launchd/com.streeka.carouselbuild.plist` now exist. It ran clean end to end, building and
  queueing a carousel unattended. **The queue is at 7 ready — about two and a half weeks,
  to roughly 2026-09-19.**

  **Still not installed, and an agent cannot install it.** `cp` into `~/Library/LaunchAgents`
  and `launchctl load` are both refused. Two lines, Sam's to run, in
  `carousel-engine/SKILL.md` under "Installing". Until then the queue does not refill on its
  own.

  **Two bugs were found by running it rather than by reading it**, both fixed and both caught
  by the wrapper's verify step: the queue sits under `.claude/`, which Claude Code protects,
  so an unattended run is refused the Edit tool on it and stops after exporting perfectly good
  slides; and the target depth was held in both the wrapper and the prompt and drifted on the
  first run that changed it.

## Next Decision Point

**Rewritten 2026-08-25. The three open items from a week ago are all resolved, and the shape of the
work has changed with them.**

**~~The content hire~~ — CLOSED 2026-08-25.** All three candidates released. Nothing pending.

**The marketing question is now downstream of marketing.** With the hire closed and both content
lines running unattended, no marketing decision on this page is the constraint. The constraint is
the step between logging in and starting a trial, which loses 83%, and it is Sam's own product
work. Do not invent marketing priorities to fill the gap — the correct posture until the onboarding
rebuild ships is: keep the machines running, keep the carousel supply stocked, and stay out of the
way.

**~~The one live marketing task: carousel supply.~~ Cleared 2026-08-26.** Publishing runs itself
(`com.streeka.carousel`, Mon/Wed/Fri) and posted carousel 3 unattended on Wednesday. Six more
carousels were built the same day, so the queue holds a fortnight. **Nothing on this page now has a
deadline on it.** The one outstanding item is two commands Sam needs to run himself to arm the
weekly build job — see the carousel engine note above.

**~~2026-09-06~~ — resolved 2026-08-23. The reel machine stays on.** Followers answered it two
weeks early: +28 in nine days against −3 in the five before. No review needed on that date.

**~~2026-08-31~~ — resolved 2026-08-23.** The pause test was underpowered and could not report, so
it was abandoned rather than run out. Carousel 1 is live and the slot is now a conversion surface
measured on clicks per 1,000 reach.

**~~Next on @streeka.cc: nothing, until roughly 2026-09-09.~~ Cleared 2026-09-02.** The weekly
build job is armed — Sam ran the two install lines on 2026-09-02 and `com.streeka.carouselbuild`
is loaded, first run Sunday 10:00. The carousel slot now builds and publishes itself end to end
with nobody in the loop. Six carousels are live, five queued.

## AI-image reel on @streeka.cc RESUMED — 2026-09-17, Sam's instruction

Sam asked for the daily AI-image post on @streeka.cc to come back. `~/.streeka-cc-PAUSE` was
**deleted on 2026-09-17**, which reverses the 2026-08-23 note that it "stays in place, on purpose".
Do not recreate it without Sam saying so.

- Dry run before resuming passed end to end (queue draw → image → overlay → music → simulated
  upload/publish); the queue was restored afterwards so nothing was consumed.
- Today's housekeeping had already run, so **the first post goes out at the 07:00 slot on
  2026-09-18**, then one a day.
- The copy queue holds **8 approved entries**, so captions repeat every 8 days. First up is the
  never-posted "What You Are Actually Buying".
- **Carousels were not switched off.** On Mon/Wed/Fri @streeka.cc gets both an AI-image reel and a
  carousel. The carousel queue was at 0 on 2026-09-17; the weekly build job runs Sunday.

## Posture set by Sam — 2026-09-02

**"Focus is stopping the leaks in the bucket. Then we can look at filling it again."**

Sam's own work is the funnel below login — the 83% loss between logging in and starting a trial,
and the churn after it. **Marketing's job until he says otherwise is to run the machines and stay
quiet.**

**He explicitly declined an investigation into the reach decline reported on 2026-09-02**, on the
grounds that it produces noise he will have forgotten in a week. Do not reopen it, do not
re-propose it in a different shape, and do not bring reach findings to him unsolicited. Record
what the numbers do here; raise something only if a machine breaks or a number moves enough to
change what he is working on.

**What was reported to him on 2026-09-02, so it is not re-derived:** @structuredsam reach ~2.2k/day
for three days against 5–9k the week before, followers flat 2,722 → 2,718 since 08-30; carousel
reach falling post to post (50, 31, 18, 14, 10); RevenueCat 28-day new customers 91 → 65 → **51**,
active users 79, active subscriptions 21, MRR $266, 8 active trials. The top of the funnel is
shrinking. It is logged, not actioned.

**All four blog posts are merged** (PRs #1–#4 on `streeka-site`, #4 merged 2026-09-02). The drafter
keeps producing; merging stays Sam's call.

**Everything is now unattended.** Autopost (8/day, 116 clips approved), carousel build and publish,
the blog drafter, and the metrics puller all run without a human. Nothing on this page has a
deadline on it and nothing is waiting on Sam.

## Machine check — 2026-09-03, 18:00

All five launchd jobs loaded and exiting clean: autopost, carousel publish, carousel build,
metrics, blog drafter. No failures, no human involvement.

- **Autopost:** running its 8/day pace on @structuredsam, 115 clips approved, 3 slots left today.
- **Carousels:** carousel 6 published itself Wednesday 2026-09-02. **6 live, 5 queued**, next
  publish Friday 2026-09-04. Build job's first unattended run is Sunday 2026-09-06 10:00 — it has
  not run yet, so the refill is still unproven in the wild.
- **Metrics:** clean pull at 11:00.

**Numbers logged, not actioned, per the 2026-09-02 posture.** @structuredsam reach came back hard
after the decline reported on 2026-09-02: 2,093 and 2,427 on 08-30/08-31, then **11,935 on 09-01
and 18,988 on 09-02**. Followers **2,718 → 2,742**. Website clicks 0 on both big days, which is the
same pattern as before — reach without visits. @streeka.cc unchanged: 99 followers, single-digit
daily reach. Nothing here changes what Sam is working on.

## A machine reel broke out — 2026-09-03

**"After dropping my tyre pressure by 15 psi for a month…"** (Template 8, published 2026-09-02,
https://www.instagram.com/reel/Dcwyt7RDgKq/) has done **27,351 reach / ~65k plays, 33 shares, 25
saves, 97 likes, 12 comments.** Sam saw the play count in-app; the API reach figure is the
reconciliation, not a correction. Against the machine's median of 245 reach and 0.26 shares/post
this is roughly 110× on reach and 127× on shares, and it is the best automated post on record
apart from the Strava news-jack, which was hand-made.

**It is a recycle, not a new asset.** The identical hook ran 2026-08-07 and took 3,900. Same
creative, 7× the outcome — so distribution luck is doing at least as much work as the hook, and
this is not a repeatable formula on its own.

**Downstream, so far:** followers **2,718 → 2,742 on 09-02**, about +24 in a day against a ~+3/day
baseline. **Website clicks 0** on 22,669 account reach. Same pattern as every other reach event
here: it buys followers, not visits.

**The one thing it needs from a human.** The caption's CTA is *"Comment GUIDE and I'll send you The
Self-Coached Cyclist's Playbook for free."* There is **no auto-DM and no responder** — the promise
is answered by hand or not at all. 12 people have commented. The Graph token cannot read or reply
to comments (the edge returns empty against a `comments_count` of 12), so an agent cannot do this;
it is in-app work. `streeka.com/guide` is live with a Kit form behind it, so the funnel from a
reply onward exists.

**Cheap tune, if it is ever wanted.** The recycle pool is **13 equipment hooks against 164 training
and mindset ones**. Equipment posts average **1,203 reach and 0.43 shares** with the outlier
excluded, against **625 and 0.25** for the rest — roughly double, on 76 posts. The pool re-airs the
top hooks by views, so the tyre hook now sits **3rd** and will come round again with no action.

## Machine check — 2026-09-05, 15:30

All five launchd jobs loaded and exiting clean: autopost, carousel publish, carousel build,
metrics, blog drafter. `~/.streeka-autopost-status.json` reads `ok`, zero consecutive failures,
last success 2026-09-05 07:00 AEST. No alarm file on the Desktop.

- **Autopost:** running. Approved pool topped up this session, 113 → **128 approved**, which
  raises the pace from 8 to **9 posts/day** at the 14-day repeat floor. 18 reviewed, 13 approved,
  5 retired — two stubs that only work with their original footage, one bike-fitter role
  incongruence, one northern-hemisphere base-season caption, and the Strava news-jack, whose
  "just made a big move" framing is three months stale even though the connector claim still holds.
- **Carousels:** carousel 7 ("Still in the garage") published itself Friday 2026-09-04. **7 live,
  4 queued.** The weekly build job's first unattended run is Sunday 2026-09-06 10:00 — still
  unproven in the wild.
- **Metrics:** clean pull, data current to 2026-09-04.

**Numbers logged, not actioned, per the 2026-09-02 posture.** @structuredsam followers
**2,718 → 2,770 across 09-01 to 09-04, +52 in four days** against a ~+3/day baseline, on the back
of the tyre-pressure reel. Reach 11,935 / 22,669 / 6,104 / 2,270 over the same four days.
**Website clicks: 1 in four days**, on roughly 43,000 reach — the same reach-without-visits
pattern, now at a scale that makes it unambiguous. @streeka.cc flat at 99 followers, single-digit
daily reach, 3 clicks on 09-03. Nothing here changes what Sam is working on.

**The tyre reel's comment CTA is still unanswered and is the only thing rotting.** Comments are
now **16** (was 12 on 2026-09-03), each one a person who asked for the playbook and got nothing.
The Graph token cannot read or reply to comments, so no agent can clear this — it is in-app work,
five minutes, and the asset behind it (`streeka.com/guide`) is live.

**Waiting on Sam, from the machine's own `pending.py`:** blog PR #5 on `streeka-site`, "what
cyclists on Reddit actually say about AI coaching", open since 2026-09-02 and mergeable. It is the
only open PR.
