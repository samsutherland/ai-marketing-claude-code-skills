# Streeka Marketing Operating State

**Updated:** 2026-08-09
**Owner:** Sam
**North star:** Trial starts that become paid users

This is the current operating snapshot. Update it when priorities, status, blockers, or
decision dates change. Do not store durable positioning here. All performance figures below
come from the databases described in `measurement.md` and can be re-queried.

## Situation

Sam starts full-time contract work on 2026-08-10. Weekly marketing bandwidth drops to close
to zero. The operating model has to change from "run a content calendar" to "run an
automated machine and make one decision a week."

## What Is Actually Running

Two Instagram accounts publish automatically from the `ContentGenerator` repository.

**@structuredsam** — 2,662 followers, 496 posts. Two content lines:

- Batches of 12–14 b-roll-and-hook trial reels. Deliberately cheap top-of-funnel chum whose
  job is to send strangers to the profile. **Publishing is automated; generating the batch is
  not.** The real record is bursts on about half of all days, an eight-day outage from
  2026-07-25 to 2026-08-01, and **nothing since 2026-08-09**. It stopped when the contract
  work started. Treat this line as off until a batch is queued.
- Sam's own footage-and-voiceover content, roughly weekly, cut with `streeka-ride-reel/`.

**@streeka.cc** — 95 followers, 30 posts. AI-generated images with text overlay, plus a few
AI UGC pieces that Sam has since stopped posting. `trial_reels_enabled` is `false` because
the account is below Instagram's 200-follower gate for the feature.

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

0. **Decide the sustainable cadence, before anything else.** The machine stopped in week one
   of the contract work. The choice is not whether to keep it — it is whether Sam's scarce
   hours go into feeding it or into the one format that measurably works. Evidence favours
   the latter: one hand-made post out-engages a full twelve-post batch, real footage produced
   18 of 19 tracked follows, and 94,472 machine reach produced 5 website clicks in 30 days.
   Recommendation: leave the machine off, ship one ride reel a week, and revisit when the
   content hire lands. See `learnings.md`, 2026-08-12.

1. Decide on the @streeka.cc-to-200 campaign. The 200 threshold is confirmed as Instagram’s
   trial-reel gate, so it is a hard entry fee, not a vanity target.
   Record: `campaigns/2026-08-09-streeka-cc-to-200.md`.
2. Follower history is now accumulating. `com.streeka.metrics` was installed and loaded on
   2026-08-09 and runs daily at 09:30 across both accounts. First usable follower trend:
   around 2026-08-23.
3. Answer whether the trial-reel machine produces followers, once two to three weeks of
   follower data exist. Do not judge trial reels on shares, saves, or website clicks — that
   is not their job.
4. Retire or rebuild the weakest hook templates once follower data can confirm the reach
   ranking.
5. Keep the AEO surface improving: recrawls, buyer guide, Australian events.

## Superseded on 2026-08-09

- ~~**"Shipping is the constraint" (learning, 2026-07-07)** is no longer true for volume.~~
  **Withdrawn 2026-08-12.** The claim rested on "roughly 12 posts a day publish without human
  involvement", which the publishing record disproves. The machine needs a human to generate
  each batch and has been silent since 2026-08-09. Shipping is the constraint again, and
  measurement is now the thing that is actually solved.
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

## Next Decision Point

**2026-09-06.** Whether @streeka.cc has reached roughly 200 followers, and whether paid
acquisition is worth continuing. By then two to three weeks of follower data should also
exist for @structuredsam, which is the first honest read on whether the trial-reel machine
does its job.
