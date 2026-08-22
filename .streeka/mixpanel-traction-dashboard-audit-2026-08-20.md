# Why the Traction Metrics graphs look wrong

**Date:** 2026-08-20
**Trigger:** Sam: "I don't trust Mixpanel — the traction metrics graphs I created, the numbers seem off."
**Board:** "Traction Metrics", id 10923350, created 2026-01-27, **last edited 2026-05-05**.
**Verdict:** The instinct was right. Three separate defects. One apparent problem is real and
is not a defect.

## The root cause

**The app was re-instrumented around May–June 2026 and the dashboard was last edited on
2026-05-05, just before it landed.** The events were renamed from Title Case
(`Get Started Button Clicked`, `SAMI Opened`) to snake_case (`auth_started`, `sami_opened`).
The board still points at the old vocabulary.

Monthly event volume, showing the handover:

| Event | Apr | May | Jun | Jul | Aug |
|---|---:|---:|---:|---:|---:|
| `Login button clicked` | 109 | 77 | 24 | **0** | 1 |
| `Streeka Sign In Success (interactive)` | 98 | 59 | 21 | **1** | 1 |
| `auth_started` | 0 | 13 | 281 | 78 | 42 |
| `auth_success` | 0 | 0 | 143 | 48 | 25 |

## Defect 1 — two charts are pointed at dead events

`Get Started Click to Sign-In Success Retention Rate (Monthly)` is named after
`Get Started Button Clicked` and `Streeka Sign In Success (interactive)`. That second event went
from 98 a month in April to **1 a month** from July. The chart will show sign-in success
falling off a cliff to near zero.

**That collapse did not happen.** `auth_success` took over the job in June. The graph is
drawing a dead event, not a dying business.

*Confidence note:* the exact event bindings could not be read back through the API — it returns
report metadata but not query definitions. This is inferred from the chart title, which names
both events, and is worth thirty seconds of confirmation in the UI before acting on it.

## Defect 2 — SAMI is double-counted

Two events fire for the same single user action, and from July they are exactly identical:

| Event pair | Jun | Jul | Aug |
|---|---:|---:|---:|
| `SAMI Opened` | 494 | **591** | **367** |
| `sami_opened` | 357 | **591** | **367** |
| `SAMI Message Sent` | 477 | **633** | **374** |
| `sami_message_sent` | 328 | **633** | **374** |

Identical counts are the signature of one action firing two events. Any chart that includes both
names doubles the number. Any chart that spans the June handover shows a step change that is
purely the second event switching on.

**This is also a live app bug, not only a reporting one** — the app is sending every SAMI
interaction twice.

## Defect 3 — retention reports are being used to answer funnel questions

Both retention charts on the board are named as conversions: `Get Started Click to Sign-In
Success` and `SAMI Opened → Generate New Week Click`. A retention report answers "of the people
who did A, how many came back and did B in each later time bucket." A funnel answers "of the
people who did A, how many went on to do B."

Sign-in happens about eight minutes after tapping Get Started — inside bucket zero. Asking a
*monthly* retention report for it will return a number that looks bizarre because it is
answering a different question from the one the title asks.

These two should be funnels.

## Not a defect — the July traffic drop is real

Both systems independently agree that new arrivals fell hard in July, so this part of "the
numbers look off" is the numbers being right.

| Month | RevenueCat new customers | Mixpanel first opens |
|---|---:|---:|
| Mar | 105 | 63 |
| Apr | 223 | 172 |
| May | 121 | 79 |
| Jun | 265 | 162 |
| **Jul** | **65** | **44** |
| Aug (to 20th) | 40 | 25 |

June was the outlier and July fell roughly 75% from it. That is worth its own conversation and
has nothing to do with instrumentation.

## Revision to this morning's claim about Mixpanel coverage

Earlier today this was reported as "Mixpanel sees about 56% of arrivals." More precisely, it
runs at **60–70% of RevenueCat every single month** — 60%, 77%, 65%, 61%, 68%, 63% from March
to August. It is a stable undercount, not a break.

That matters, because a stable undercount means **Mixpanel's ratios and trends are usable; its
absolute levels are not.** The setup-funnel conclusions in
`setup-funnel-diagnosis-2026-08-20.md`, which rest on ratios, survive. Any headcount taken from
Mixpanel should be treated as roughly two thirds of the truth.

The likely cause is SDK initialisation timing — `$ae_first_open` firing after some users have
already bounced, or not at all on some install paths. Worth confirming, and it is a smaller
problem than it first appeared.

## What to do

1. **Repoint the two auth charts** at `auth_started` and `auth_success`, and rebuild them as
   funnels rather than retention reports.
2. **Fix the double-firing SAMI events in the app.** Pick one name, remove the other. Until
   then, treat every SAMI count on the board as roughly double.
3. **Treat anything on this board dated before June as a different measurement system.** The
   vocabulary changed underneath it; series that cross the handover are not continuous.
4. **Use RevenueCat for headcount, Mixpanel for shape.** That division is reliable and neither
   system does both jobs well.
5. **Ask separately why June was triple every other month, and why July fell back.** That is a
   real signal currently hidden inside a broken dashboard.
