# Streeka Marketing Learnings

Record durable, evidence-backed lessons here. Keep event-specific observations in campaign records. When evidence overturns a lesson, mark it superseded rather than silently deleting it.

## 2026-06-17: Match topic breadth to funnel job

Broad, universal cyclist pain can earn cold distribution. Narrow technical AI content is better treated as conversion or depth content.

Evidence: the self-coached cyclist reel reached about 127,000 views; the AI prompt reel reached 4,094 views with a 0.3% share rate and four follows.

Decision: use broad pain for reach, then ladder into narrower AI education and offers.

## 2026-06-19: Adaptation alone is not defensible

Competitors increasingly claim they rebuild training around real life.

Decision: lead with conversation and explainability. Keep messy-week adaptation as support.

## 2026-07-07: Shipping is often the constraint

Several strategies, scripts, funnels, and automation paths were already built but inactive.

Decision: inspect and activate existing work before commissioning new systems or content.

## 2026-07-19: Third-party authority moves AI visibility

The Bicycling Australia review and comparison-page cluster materially improved branded and narrow competitive retrieval.

Decision: prioritise credible editorial inclusion and category roundups over further vendor-page volume when trying to enter broad category answers.

## 2026-08-09: An unread log is the same as no instrumentation

The Instagram metrics job ran on schedule every morning for four months and printed
`follows=None profile_visits=None` on every line. The API had withdrawn per-media support
for those metrics, the script silently fell back to a reduced set, stored reach in a column
labelled `views`, and discarded shares, saves, comments, and likes. Nothing failed. Nobody
read the log. A separate account's token expired on 2026-07-13 and went unnoticed for four
weeks for the same reason.

Decision: automated collection must fail loudly and exit non-zero, never degrade quietly.
When a metric is missing from a report, check whether it is being collected before
concluding anything about performance. See `measurement.md`.

## 2026-08-09: Real people acquire followers. Generated content does not.

Per-post follows on @streeka.cc over three months: Sam to camera and the Streeka × Pastries
collaboration produced 18 follows across three posts. Nine AI-generated-image reels with
text overlay produced one follow between them. On @structuredsam over the same week, four
hand-made founder posts produced 14 shares against the automated machine's 8 from sixty
posts and eleven times the reach.

Decision: any format whose job is acquisition must feature a real, identifiable person.
Generated and no-person formats can carry reach and can fill a feed, but do not fund them as
growth. This settles the Line A question in the content-engine role spec in favour of real
club riders, and removes AI video generation from the hiring profile.

Confidence: moderate to high. Small absolute numbers on one account, but the split is large
and consistent across two accounts and two different metrics.

## 2026-08-09: Reach and intent are different products

Over 761 posts, @structuredsam converted 94,157 reach into 7 website clicks in 30 days.
@streeka.cc converted 1,839 reach into 23. Roughly 2% of the reach produced three times the
clicks. On both accounts, days with no publishing converted reach into profile views at a
better rate than days with publishing.

Decision: judge each surface on the job it has. Trial reels exist to move strangers to the
profile and must be measured on followers and profile views, not on clicks, shares, or
saves. Do not read a high-volume account's reach as demand, and do not read a small
account's low reach as failure.

## 2026-08-12: The machine was never autonomous

`state.md` described roughly twelve posts a day publishing from `ContentGenerator` "without
human involvement", and that description was used to justify treating volume as solved. The
actual publishing record on @structuredsam is bursts, not a cadence: 12–14 posts on about half
of all days, a total eight-day outage from 2026-07-25 to 2026-08-01, and **nothing at all since
2026-08-09** — three days after Sam started full-time contract work on 2026-08-10. Sam confirms
the cause: the job. The pipeline publishes automatically once a batch exists, but generating and
queueing that batch is manual.

Account reach follows the publishing record exactly: 469 → 58 a day through the dead week,
8,000–11,000 on publishing days.

Decision: **shipping is the constraint again.** The 2026-08-09 note superseding the 2026-07-07
"shipping is often the constraint" learning was wrong, and is itself now withdrawn. Before any
automation is credited as bandwidth relief, verify it against its own publishing record rather
than its design — the question is not "does it run unattended?" but "what does it need from a
human, and what happens the week that human disappears?" This one needed a batch, and it stopped
in Sam's first week.

**Second cause, found 2026-08-13.** The human trigger was not the only thing wrong. Every
source clip lives in OneDrive as a **dataless placeholder** — 525 MB logical, 12 KB actually on
disk — and the OneDrive client was not running, only its file-provider stub. ffmpeg cannot open
a placeholder without hydration, so a publish run fails clip by clip, potentially after posting
part of a batch. A manual run on 2026-08-13 failed on all three reels for this reason alone.

So the erratic publishing record has two independent causes, and only one of them was Sam's
time. Assets are now copied to `~/.streeka-assets/` and the autopost preflight refuses to start
unless a clip has real blocks on disk.

Decision, generalised: when a pipeline is described as automated, verify its *inputs* are
present, not just that its code runs. Cloud-synced source assets are not inputs, they are a
promise of inputs.

Corollary: do not spend scarce founder hours feeding a system whose output has no measured
downstream effect. Over the same 30 days the machine converted 94,472 reach into 5 website
clicks. One hand-made post did 45 likes and 4 comments in 24 hours against 70 likes and 2
comments from a full twelve-post batch.

## 2026-08-17: A feature gate is only worth crossing if what is behind it is worth having

The @streeka.cc-to-200 campaign correctly reframed 200 followers as an entry fee rather than a
vanity metric — 200 is Instagram's hard threshold for trial reels — and then stopped one question
short. It never asked what the fee buys.

What it buys is the high-volume b-roll-and-hook line switched on for @streeka.cc. Over the 30 days
to 2026-08-16 that line produced 86,686 reach and **4 website clicks** on @structuredsam, where it
already runs. @streeka.cc produced **22 clicks from 1,963 reach** over the same window — 243× the
click rate on 2% of the reach. Succeeding at the campaign would have imported the low-intent
characteristics of one account onto the only account showing buying intent.

Decision: when a campaign's objective is to unlock a capability, measure that capability's output
where it already runs before paying to unlock it elsewhere. "What is this threshold worth?" is
the wrong question. "What does the thing behind it actually produce?" is the right one.

Confidence: high. Both sides of the comparison come from the same 30-day window in the databases
named in `measurement.md`, and the gap is two orders of magnitude.

## 2026-08-22: Snapshot a trial reel's insights before graduating it, or the result is unrecoverable

A hand-cut talking-head reel was published as a trial reel to @structuredsam on 2026-08-21 and
graduated to the main feed the next day, before any insights snapshot was taken. The trial result
is now permanently unknowable.

Instagram exposes one blended figure per media. There is no phase split, no time series, and the
API rejects `breakdown=follow_type` on both `reach` and `views` for this media
("Incompatible breakdowns"). Once a trial reel is graduated, non-follower and follower activity
are summed into the same counters with no way to separate them.

This produced a real analytical error, recorded here so it is not repeated: an earlier version of
this entry claimed the post achieved 5× the account's median engagement rate. That was withdrawn.
It divided likes accrued largely *after* graduation (main feed, warm audience) by views accrued
largely *before* it (trial, cold audience), then benchmarked the ratio against a trial-only median.
Three mismatched populations in one number. Nothing about relative engagement can be concluded
from this post.

Decision: pull per-reel insights immediately before graduating any trial reel, and record the
snapshot against the post. Without it, graduating destroys the measurement — which is a real cost,
because deciding whether the trial format suits a given content type is exactly what the trial is
for. Row 1220 in `reels.db` is flagged in `sense_check_summary` as contaminated so it does not
pollute growth-mode baselines.

Open question, still unanswered: whether hand-made narrative underperforms on cold distribution.
It is plausible — a confessional gives a non-follower little to grip — and it agrees with
[2026-08-09: Real people acquire followers. Generated content does not.]. But this post did not
test it. Answer it with the next hand-made piece, snapshotted before graduation.

Confidence: high on the measurement rule, which follows from the API's behaviour and is
reproducible. Zero on any performance claim from this post.

## 2026-07-20: Ride the news without inventing an enemy

Timely category news is a useful distribution hook, but the critique must address the shared premise rather than misrepresenting a competitor's product.

Decision: honour the cyclist's aspiration, verify feature claims, and counter-position on the fit between the method and the rider's real life.

