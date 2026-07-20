# Meta Test — Bowral / Event-Timed (Jul 2026)

**Status: ⏸️ PAUSED (Sam, 2026-07-17).** Don't build or launch until Sam un-pauses. The 12–16wk
event-timing window runs out around late Aug, revisit before then or retarget the thesis at a later event.

**Filed:** 2026-07-07 · Owner: Sam · Part of [[sprint-2026-07-07]] · Skills: `paid-ads` + `ad-creative`
**What this is:** the small, event-scoped paid test approved in the sprint (decision A). First paid spend
(Q3 plan was organic-first), so it's deliberately tiny and designed as a *clean read on one thesis*, not a
channel commitment.

**The thesis being tested:** cold cyclists, targeted at the ~12–16 week mark before a gran fondo they're
likely riding, will respond to the "plan that survives a real week" hook. Bowral (18 Oct, ~14 wks out) is
the first instance.

---

## ⚠️ Three things to get right before spending a dollar

1. **Landing page — do NOT use `streeka.com/bowral`.** That page is warm, club-insider, discount-led
   ("the Pastries cycling club is riding together"). Cold ad traffic has never heard of Pastries — sending
   them there is an ad↔page mismatch (the skill's #1 conversion killer). **Cold traffic needs a public
   page.** Options, best first:
   - The public event-offer page ([[landing-page-event-offer-v1]], "be ready for your event in 12 weeks") **if it's deployed** — confirm the live URL.
   - Failing that, the main site / press page.
   - *Ideal (not this sprint): a public "Bowral Classic training plan" page for perfect message-match.*
   **→ Blocker: confirm which public URL is live. (decision needed)**

2. **Attribution is genuinely hard for an app funnel** (ad → page → App Store → download → in-app trial).
   Meta can't see the in-app trial without the Meta SDK wired into the app. The skill is blunt: a campaign
   without tracking is guesswork. **Pragmatic plan for a $200 test:** optimise for a *cheap upper-funnel*
   event (landing-page view / outbound App Store click), judge on **cost-per-landing-page-view** and
   **outbound CTR**, and eyeball any RevenueCat trial lift during the flight (same method the Bowral
   campaign already uses). Don't optimise for "trial" — the budget will never gather enough signal on a
   rare, unattributable event.

3. **This is a two-stage test, not a conversion campaign.**
   - **Stage 1 (this sprint):** cheap Traffic/engagement test → find the winning angle + audience.
   - **Stage 2 (only if Stage 1's clicks are cheap and intent looks real):** a proper conversion campaign
     with the Meta SDK / a web signup event wired up. Don't skip to Stage 2.

---

## Campaign architecture (Stage 1)

```
Campaign: META_Traffic_NSW-Cyclists_Bowral_2026Q3
  Objective: Traffic (optimise: landing-page views)  — NOT conversions (no in-app signal yet)
  Budget: AUD $15–20/day · ~12–14 day flight · ≈ $200–280 total (Advantage+ / CBO)
  ├── Ad Set A: NSW cyclists — event/fondo interests
  │     ├── Ad 1: Angle "Messy week × event"     (🟢 proven hook)
  │     ├── Ad 2: Angle "14 weeks — start ready" (🟡 event-timing angle — the actual thesis)
  │     └── Ad 3: Angle "Coach that explains why"(🟡 positioning pillar)
  └── (hold Ad Set B — broad NSW cyclists, no fondo interest — as the Stage-1.5 expansion if A works)
```
Keep it to **one ad set, 3 ads** to start (micro-budget fragments if split further). Let Meta's Advantage+
placements run; don't hand-pick placements at this budget.

### Budget rationale
Testing phase = spend to *learn the angle*, not to scale. One audience, 3 creatives, one cheap objective.
50 conversions/week to exit learning is impossible on an app-install event at $200 — that's exactly why we
optimise for landing-page views (cheap, plentiful signal) at Stage 1.

---

## Audience targeting brief

| Field | Value |
|---|---|
| **Location** | NSW — Sydney + Southern Highlands + Wollongong/Illawarra (Bowral catchment). Tighten to a radius if reach allows. |
| **Age** | 30–55 (the desk-job-cyclist ICP) |
| **Interests** | Cycling, Road bicycle, Gran Fondo, Cycling club, Strava, Zwift, Garmin, Wahoo, Rapha, MAAP, Cyclingnews. *Note: "Bowral Classic" itself is likely too small to target as an interest — reach the riders via the cycling-stack interests + NSW geo.* |
| **Exclusions** | Existing customers (upload the ~40-subscriber list as a custom audience) + anyone who's engaged/installed. |
| **Lookalikes** | Skip — ~40 customers is too small a seed for a reliable LAL. Revisit at Stage 2. |

---

## Ad creative set — cold / awareness-to-consideration

Problem-led (they don't know us). Voice rules applied: **no em dashes, "chat with" never "talk to,"
Australian, real deadline not fake urgency.** First ~125 chars carry the hook (before Meta's "…more" fold).

```
[Ad 1 — Messy week × event] | Meta Feed/Reels | Awareness  🟢 proven hook
Primary: "You entered the Bowral Classic. Then work blew up, you missed a week, and the plan you
          paid for doesn't care. Streeka is an AI coach you chat with that rebuilds the week around
          the one you actually got." (first line 110 chars, strong pre-fold)
Headline: "A Bowral plan that survives real life" (37)
CTA: Learn More
```
```
[Ad 2 — 14 weeks, start ready] | Meta Feed/Reels | Consideration  🟡 the thesis
Primary: "14 weeks to the Bowral Classic. Long enough to arrive ready for 85, 120 or 150km, if your
          plan bends when your week does. Chat to an AI coach that reworks it when life gets in the way." (first line 118)
Headline: "14 weeks to Bowral. Start ready." (32)
CTA: Learn More
```
```
[Ad 3 — Coach that explains] | Meta Feed/Reels | Consideration  🟡 positioning pillar
Primary: "Most training apps hand you a wall of numbers and leave you to it. Streeka is an AI coach
          you chat with that rebuilds your Bowral plan when the week falls apart, and tells you why it
          changed each session." (first line 65, then payoff)
Headline: "An AI cycling coach that explains itself" (40 — at limit)
CTA: Learn More
```
```
[Ad 4 — reserve / group angle] | Meta Feed/Reels | Awareness  🟡 hold for round 2
Primary: "Training for a gran fondo around a full time job is a puzzle. Streeka fits the plan to the
          week you actually get, counts your group rides as training, and adapts when Tuesday disappears."
Headline: "Ride Bowral without a perfect week" (34)
CTA: Learn More
```

**Visual:** repurpose the existing Bowral reel backlog (per [[bowral-messaging-and-socials]] — don't shoot
new). Vertical for Reels/Stories, square for feed. Captions burned in (85% watch muted). Native-feel > polished.
Keep on-screen text minimal.

---

## Pre-launch checklist
- [ ] **Public landing page URL confirmed** (NOT streeka.com/bowral) + UTM tags (`utm_source=meta&utm_campaign=bowral_test`)
- [ ] Meta Pixel firing on the landing page (page view + outbound App Store click as events)
- [ ] Landing page loads <3s, mobile-first
- [ ] Existing-customer exclusion list uploaded
- [ ] Budget cap set ($15–20/day), flight end-date set (~14 days)
- [ ] Creative captioned + correct aspect ratios
- [ ] (Optional) a distinct promo/UTM so RevenueCat redemptions can be roughly attributed to the test

## How we judge it (Stage 1 success = does the angle resonate cheaply?)
| Metric | Read |
|---|---|
| **Cost per landing-page view** | The core Stage-1 number. Cheap = the hook + audience work. |
| **Outbound CTR → App Store** | Intent signal past the page. |
| CPM / CTR by ad | Which *angle* won (Ad 1 vs 2 vs 3) — the real learning. |
| RevenueCat trial lift (eyeballed) | Directional only; too small to attribute cleanly at $200. |

**Decision rule:** cheap LPVs + healthy outbound CTR on ≥1 angle → build Stage 2 (conversion campaign +
proper tracking) and repeat the playbook on the next fondo/marathon at its 12–16wk mark. Expensive/flat →
kill; the thesis (paid, cold, event-timed) didn't hold, and organic-first stands.

---

## What I need from you to launch
1. **Public landing URL** — is [[landing-page-event-offer-v1]] deployed and where? (blocker #1)
2. **Pixel** — is the Meta Pixel already on the site, or does it need adding first?
3. **Budget confirm** — AUD ~$15–20/day for ~2 weeks (≈ $200–280) OK?
4. **Ad account** — is a Meta Business/ad account + payment method already set up, or is that step zero?
```
Links: [[sprint-2026-07-07]] · [[campaign-bowral-classic]] · [[bowral-messaging-and-socials]] ·
[[positioning-2026-06-19]] · [[voice-guide-sam-sutherland]]
```
