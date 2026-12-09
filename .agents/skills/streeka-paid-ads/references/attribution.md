# AdAttributionKit at Streeka's scale

**Verified 2026-08-22** against Apple's AdAttributionKit documentation:
`receiving-ad-attributions-and-postbacks`, `identifying-the-parameters-in-a-postback`,
`receiving-postbacks-in-multiple-conversion-windows`.

Sam is adding AdAttributionKit to the app. This file records what it will and will not
return, because the gap between the two changes what the automation can safely do.

## What the framework gives you

Three conversion windows, counted from the user's first app launch:

| Window | Days | Carries | Arrives |
|---|---|---|---|
| 1 | 0-2 | fine `conversion-value` (6-bit, 0-63) at Tier 2-3; coarse low/medium/high at Tier 1 | 24-48h random delay after the window closes or is locked |
| 2 | 3-7 | `coarse-conversion-value` only, at every tier | 24-144h random delay |
| 3 | 8-35 | `coarse-conversion-value` only, at every tier | 24-144h random delay |

Attribution windows for the click itself: **30 days** for click-through, **24 hours** for
view-through. The device has 60 days after install to send the first conversion value.

The advertised app can opt in to receive **a copy of the winning postback** at its own server
endpoint, sent at the same time as the ad network's copy. Do that. It means Streeka holds its
own attribution data rather than reading Meta's account of it.

## The constraint that matters — postback data tier

Apple assigns a **postback data tier** per app download, based on crowd size: the advertised
app, the publisher app or domain showing the ad, the install country, and the source
identifier. The tier decides what the postback is allowed to contain.

| Tier | First postback contains | Second and third postbacks |
|---|---|---|
| 3 | 2/3/4-digit source id, fine conversion value, publisher id, country | 2-digit source id, coarse value |
| 2 | 2/3/4-digit source id, fine conversion value | 2-digit source id, coarse value |
| 1 | **2-digit source id**, coarse value only | 2-digit source id, coarse value |
| 0 | **2-digit source id, nothing else** | **Not sent at all** |

Apple's rule: "If the highest postback data tier is Tier 1 or Tier 0, the system always
selects the two-digit source identifier."

**Streeka runs roughly 33 installs a month in a single country.** That crowd size sits at the
bottom of this scale. Plan for Tier 0 or Tier 1 and treat anything better as upside.

Three consequences, in order of how much they cost:

1. **You will not learn which individual ad worked.** Per-ad granularity needs the three- or
   four-digit hierarchical source identifier, which only appears at Tier 2 and above. At two
   digits you get campaign-level resolution at best. Build the source-identifier hierarchy so
   the **first two digits carry the thing most worth knowing** — the creative concept, not the
   campaign name — because the lower digits may never arrive.
2. **At Tier 0 there is no trial-conversion signal at all.** Only the first postback is sent.
   Windows 2 and 3 never arrive, so nothing after day 2 is measurable through this pipe.
3. **Paid conversion is late and coarse even at Tier 1+.** A 14-day trial converts inside
   window 3 (days 8-35). That window carries only a low/medium/high value, closes on day 35,
   then waits a random 24-144 hours. The earliest a paid-conversion signal lands is around
   **day 36-41 after install**, as one of three buckets.

## What this means for optimisation

**Optimise on cost per trial start, not on paid conversion.** Trial start happens at or near
first launch, which puts it inside window 1 — the only window with fine granularity, and the
only one Tier 0 sends at all. It is the deepest event that is reliably measurable.

The CAC ceiling in `economics.md` is already expressed as **$31 per trial start**. That was
derived before this was known and happens to be exactly the right target metric. Keep it.

Paid conversion stays a monthly cohort check against RevenueCat, not a per-campaign signal.

## Proposed conversion value schema

For the app work. The fine value is 6 bits, 0-63; the coarse value is three buckets, so every
window needs a sensible coarse fallback for when the tier drops.

**Window 1, days 0-2 — furthest step reached**

| Fine | State | Coarse |
|---:|---|---|
| 0 | Installed, no auth | low |
| 1 | Auth complete | low |
| 2 | Onboarding complete | medium |
| 3 | Plan generated | medium |
| 4 | Paywall shown | medium |
| 5 | **Trial started** | high |
| 6 | Trial started and wearable connected | high |

**Lock the window-1 postback the moment the value reaches 5.** Locking finalises it early and
starts the 24-48 hour delay immediately, which pulls the signal forward by up to two days. Do
not lock before that — locking at install throws away the trial-start signal for that user.

**Window 2, days 3-7 — early engagement:** low = no sessions since day 2, medium = active,
high = active and still in trial.

**Window 3, days 8-35 — the money question:** low = trial expired unconverted, medium = trial
converted to paid, high = converted and still active past day 30.

Reconcile every postback against RevenueCat. The postback says which ad concept produced it;
RevenueCat says what it was worth. Neither is complete alone.

## What still has to come from elsewhere

- **Absolute counts and revenue** — RevenueCat. Postbacks are per-install and lossy.
- **The install-count discrepancy** — still unresolved, still the thing that decides whether
  paid is viable. AdAttributionKit does not settle it. See `economics.md`.
- **In-app funnel diagnosis** — Mixpanel. Postbacks tell you a user reached step 5; only
  Mixpanel tells you where the other users stopped.
