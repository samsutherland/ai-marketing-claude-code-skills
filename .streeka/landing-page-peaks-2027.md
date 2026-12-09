# Landing Page: Peaks Challenge 2027 countdown

**URL:** `streeka.com/peaks` · **Drafted:** 2026-11-28 · **Status:** draft, needs Sam's sign-off
**Traffic:** cold Meta ads ([campaign record](../.agents/skills/marketing-os/campaigns/2026-11-28-peaks-countdown-meta.md)).
These visitors have never heard of Streeka. This page has to do what the App Store listing didn't:
make them want the app before they reach the store.

Event facts (checked 2026-11-28, Bicycle Network): Sunday 7 March 2027, 235 km, 4,000+ m of
climbing (Tawonga Gap, Mt Hotham, the back of Falls Creek), 13-hour cut-off.

---

## HERO

**Eyebrow:** `{N} weeks til Peaks`  ← updates each week; see build notes

**Headline:**
We'll get you to the start line ready. The finish is yours.

**Subhead:**
235 km, 4,000 metres of climbing, and Christmas in the middle of your training block. Streeka
builds your plan to 7 March, and when the week falls apart, you chat with SAMI and it tells you
what now.

**CTA:** Start your Peaks plan free →  (App Store campaign link, `ct=meta_peaks`)

**Under the button:** Free for two weeks. iPhone and Android.

---

## THE PROBLEM

You entered Peaks. Now there are {N} weeks between you and Hotham.

Most plans assume every one of those weeks goes to plan. They won't. There's work, the kids,
a Christmas that eats ten days, a January heatwave, a cold that hangs around. A fixed plan
doesn't care. You're left to work out on your own whether skipping a session matters, whether
to make it up, and whether you're still on track.

That's the bit that wears you down. Not the climbing. The guessing.

---

## HOW IT WORKS

**1. Set Peaks as your goal.**
Tell SAMI the date and how many hours you really have. You get a plan that runs to 7 March.

**2. Ride. Streeka reads it.**
It connects to Garmin and Wahoo. No FTP test needed: it works out your threshold from the
rides you already do.

**3. Chat with SAMI when life gets in the way.**
Missed Tuesday? Away for Christmas? Ask "what now?" SAMI changes the plan and explains why,
so you know you're still on track.

---

## WHY IT'S DIFFERENT

- **You chat with it.** Not a dashboard you have to decode.
- **It tells you why.** Every change comes with a reason.
- **Built by a rider with a job.** Sam built Streeka for his own training, and still uses it.

**Proof:** "I actually found it genuinely useful." Bicycling Australia, July 2026 (link the review).

---

## FAQ

**Is this an official Peaks Challenge plan?**
No. Streeka isn't connected to Bicycle Network. It's a coach for your training, with Peaks as
your goal.

**I've only got 6 to 8 hours a week. Is that enough?**
Tell SAMI what you have and it plans around that. It won't pretend you have more.

**What does it cost?**
Free for two weeks, then A$29 a month. Cancel any time.

**Does it work with Strava?**
Not directly. It connects to Garmin and Wahoo.

---

## CTA (bottom)

**Headline:** {N} weeks til Peaks. Get to the start line ready.
**Button:** Start your Peaks plan free →

---

## Build notes

- **Countdown:** compute `{N}` from today to 7 March 2027 in the page (weeks, rounded down) so it
  never goes stale. The ads run on the same number.
- **One button, straight to the App Store** via
  `https://apps.apple.com/app/apple-store/id6477632458?pt=126903895&ct=meta_peaks&mt=8`
  (Sam to create the `meta_peaks` campaign link in App Store Connect). On Android, show the Play link.
- **Track the button tap** as an event in the site analytics. Tap rate on this page is the main
  thing the test can measure reliably.
- **No Peaks or Bicycle Network logos.** Use the event name descriptively only.
- Hero image: Sam climbing, real ride footage; not stock.

## Check before publishing

- [ ] Price and trial wording match what the app does now (paywall appears in week 2–3; "free for
      two weeks" still right?).
- [ ] Onboarding lets a rider set a dated event goal (7 March) after the new release.
- [ ] "Explains why" holds for plan changes in the new release.
- [ ] Bicycling Australia quote: OK to use with a link (it's published editorial).
