# Spec: Stop the onboarding welcome event firing for existing users

**For:** a coding agent working in the Streeka app repo (Flutter)
**Owner:** Sam · **Written:** 2026-11-11
**Background:** MarketingBrain `.streeka/onboarding-baseline-2026-08-22.md` (the pre-rebuild
funnel this has to be compared against)

## Goal

Make `onboarding_stage_viewed` mean what it says: a person actually being shown an onboarding
screen during onboarding. Today it also fires when people who finished onboarding long ago
open the app, so the top of the onboarding funnel counts regular users as new starters.

## The bug

On build **1.2.5**, `flow_version: coach-led-v1`, iOS and Android, between 2 and 11 Nov 2026:

- `onboarding_stage_viewed` with `stage: looking`, `screen: welcome` was recorded for about
  **17 people**. Only **3** first opened the app in that window.
- Two of them are established users. They have Garmin connected, use SAMI, log workouts and
  use the planner. They recorded **11 and 13** welcome views. That is roughly one for each
  `app_open` (12 and 14), so the welcome event fires on about every launch.
- In Mixpanel this reads as 15 of 17 people leaving at the first screen. That isn't true.

The cause has not been found. It is one of two things, and the fix is different for each:

1. **The welcome screen really is shown briefly** on launch (it renders before routing
   redirects a signed-in, onboarded user). If so, that is a visible routing flash as well as a
   tracking problem. Fix the routing, not just the event.
2. **The event fires without the screen being shown**, for example on widget build, route
   construction or an initial state, even though the user never sees it. If so, move the event
   to the point where the screen is actually displayed in an onboarding run.

Find out which it is before changing anything, and say which in the PR.

## Also check (lower priority, same code path)

Two people who finished the whole flow were later recorded on the **consent** screen
(`stage: looking`, `screen: consent`) again. One was back within half an hour, the other the
next day. Find out whether they were really sent back into onboarding, the consent screen is
reachable from somewhere else on purpose, or this is the same false-fire. Report what you
find. Only fix it in this PR if it's the same root cause. Otherwise describe it in the PR and
stop.

## What to change

- `onboarding_stage_viewed` fires only when an onboarding screen is shown to a user whose
  onboarding is not complete. That covers a first run, or a user returning to finish an
  onboarding they abandoned.
- It fires once per screen display, not once per rebuild.
- Do not fire it for users who have completed onboarding, whatever the launch path is: cold
  start, resume from background, deep link, or a notification tap.
- If the cause turns out to be (1), fix the routing so onboarded users never see the welcome
  screen at all.

## Do not change

- **Event names and property names.** `onboarding_stage_viewed`, `stage`, `screen` and
  `flow_version` stay exactly as they are. The rebuild's results are being compared against a
  frozen baseline, and a rename breaks that comparison.
- `onboarding_stage_committed`, the `onboarding_*_outcome` events, `app_open`, or any
  auth, paywall or RevenueCat code.
- The paywall timing. It comes later on purpose, when a user reaches week 2–3 of training and
  uses SAMI. This bug has nothing to do with it.

If the fix needs any of these to change, stop and ask Sam.

## Done when

1. A test shows that launching as a user with onboarding complete sends no
   `onboarding_stage_viewed` event. Cover a cold start and a resume from background.
2. A test shows that a fresh install sends exactly one `welcome` view, followed by the next
   screens in order.
3. On a debug build with Mixpanel's live view open:
   - Signed in as an onboarded user, cold-launch the app three times and background/resume
     twice. You should see `app_open` events and **zero** `onboarding_stage_viewed`.
   - On a fresh install, you should see one `welcome` view and the flow continuing normally.
4. The PR says:
   - which cause it was, (1) or (2)
   - what you found about the consent-screen return
   - the **first app version** that carries the fix, so the data before it can be filtered or
     discounted.

## Constraints

- Don't release, submit to the App Store or Play Store, or change anything in the Mixpanel
  project without Sam's sign-off.
- Some identity and subscription tracking changes are also waiting for review in this repo.
  Keep this PR separate from them, so either can ship without the other.
- Don't backfill or delete historical Mixpanel data. The fix version from the PR is how old
  data gets handled.
