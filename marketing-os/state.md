# Streeka Marketing Operating State

**Updated:** 2026-08-16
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

| Account | 2026-08-08 | 2026-08-13 | 2026-08-16 | Net to 08-16 |
|---|---:|---:|---:|---:|
| @structuredsam | 2,663 | 2,660 | 2,671 | **+8** |
| @streeka.cc | 95 | 97 | 97 | **+2** |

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
2. Follower history is now accumulating. `com.streeka.metrics` was installed on 2026-08-09 and
   runs daily across both accounts. **Rescheduled 09:30 → 11:00 on 2026-08-15:** Instagram does
   not publish the previous day's account data until after ~10:00 AEST, so every 09:30 run
   logged "All pulls completed cleanly" while silently returning nothing newer than two days
   old. No data was lost — the puller re-reads a 7-day window — but the database was
   permanently a day staler than it needed to be. First usable follower trend: around
   2026-08-23.
3. Answer whether the trial-reel machine produces followers, once two to three weeks of
   follower data exist. Do not judge trial reels on shares, saves, or website clicks — that
   is not their job.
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

## Content Hire — active, and gating Priority 0's "revisit"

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

## Next Decision Point

**2026-08-31 — does @streeka.cc get its daily posts back?** Check website clicks over the pause
window against the ~1/day it ran at before 2026-08-08. Recover = leave the line off permanently.
Flat = the posts were neutral, turn them back on with `rm ~/.streeka-cc-PAUSE`.

**2026-09-06 — is the reel machine on @structuredsam worth keeping?** The 200-follower question is
gone; Sam closed that campaign on 2026-08-17. What remains is the honest read on the machine
itself, on followers, with two to three weeks of data. The early signal is better than expected:
+11 followers in the three days after it resumed, against −3 the week before.

**Before both, week of 2026-08-17: the content hire.** Three interviews Tue/Wed and Thu-or-Fri,
Hazel's written work lands Thu 20 or Fri 21, decision after that. Do not decide Wednesday night.
