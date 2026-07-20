# AI Discoverability Audit: Streeka — 60-Day Re-Audit (2026-07-19)

Comparison against baseline 2026-05-20 (11/30) and 30-day re-audit 2026-06-17 (13/30).
Method: live web search (approximates grounded retrieval used by Perplexity / ChatGPT-with-search /
Meta AI) + direct crawl of streeka.com surfaces. **Not** tested directly: ChatGPT, Perplexity, or
Meta AI's own UIs (see Self-Critique). One user-reported data point folded in: **Meta AI is citing
the Bicycling Australia review and describing Streeka as "Sydney based"** (Sam, 2026-07-19).

---

## Headline

**Score: 18/30 (Moderate — +5 vs 30-day, +7 vs baseline). Biggest single jump yet, and the first
time Streeka crosses out of "Weak."** The two levers pulled since June both fired:

1. **The Bicycling Australia review (published 2026-07-13) is already the #2 result on bare brand
   queries** and the #1 result on "Streeka review" queries — its positive verdict, SAMI, pricing,
   and Sam's framing are now what AI search *says* about Streeka. It lifted Recognition, Accuracy,
   Sentiment, and Authority in one hit.
2. **The comparison/AEO cluster is being retrieved and cited — but only on narrow queries.**
   Spoked-replacement queries: Streeka owns #1 AND #2 and is *named as the recommended
   alternative* in the AI answer. "Streeka vs JOIN": the compare cluster's exact positioning
   language ("coach you can talk to," "explains why each session moved," the "I'm cooked, should
   I still do Saturday?" example) is quoted back verbatim.

**What still hasn't moved: broad category queries.** "Best AI cycling training app," "app that
adapts when you miss workouts," "TrainingPeaks alternative," "which AI cycling app," and even
"best AI cycling coach app **Australia**" — zero Streeka in all of them. Cycling Coach AI's
programmatic pages took #1 on four of six category searches, and a new independent roundup
(aitoolsbakery.com, appears in 3/6 category searches) lists 7 apps without Streeka.

---

## Scores vs Baseline

| Dimension | Baseline 05-20 | 30-Day 06-17 | 60-Day 07-19 | Δ (60 vs 30) |
|---|---|---|---|---|
| Recognition | 2 | 3 | **4** | +1 |
| Accuracy | 2 | 3 | **4** | +1 |
| Sentiment | 3 | 3 | **4** | +1 |
| Category Presence | 1 | 1 | **2** | +1 |
| Authority | 1 | 1 | **2** | +1 |
| Competitive Position | 2 | 2 | **2** | 0 |
| **TOTAL** | **11** | **13** | **18** | **+5** |

---

## What moved

**Recognition 3→4.** "What is Streeka?" returns streeka.com #1, the BA review #2, a Streeka
compare page #3, plus /about. The synthesized description is coherent and specific: AI coach you
chat with, SAMI, reads Garmin/Wahoo, rebuilds the week, explains changes, iOS+Android, 2-week
trial, $14 US / $29 AU. Localised pricing surfaces correctly. (Model-native knowledge is still
zero — it's all grounded retrieval — expected at this size.)

**Accuracy 3→4.** Founder, SAMI, platforms, pricing, integrations all correct. Two residuals:
- The old **"seamlessly integrates with your fitness app to showcase your training streaks"**
  line still appears in blended answers, attributed to streeka.com/about — but the **live page
  and site source contain zero streak language** (verified 2026-07-19). It's a stale search-index
  cache of the pre-fix page. Fix is a Google Search Console recrawl request for /about + homepage,
  not new content.
- Looser queries still collide with Streaka / Streek / Streaks habit apps (the name fights us;
  the entity pages are winning the argument on branded queries, losing on vague ones).

**"Sydney-based" is now the dominant frame — reclassified from bug to strategy.** The BA
headline ("Aussie startup") is what retrieval quotes, and Meta AI leads with it. Per Sam's call
(2026-07-19): **lean in.** This kills the old Critical #2 (Prospeo/F6S geo scrub) as a *fix* —
it's now an amplification play instead (see Opportunities).

**Sentiment 3→4.** First third-party review, positive with specific reasons, surfacing on review
queries: "I think it's great," "genuinely useful," "better than generic fitness apps but cheaper
than a human coach." One recurring caveat retrieval also repeats: **"$29/month hard to justify
as a novelty."** That sentence is now part of Streeka's AI-visible record — worth a future
counter-signal (annual plan? value framing?). Still <10 App Store reviews → no aggregateRating.

**Category Presence 1→2.** The breakthrough is real but narrow:
- **Spoked queries: owned.** #1 (streeka.com/spoked/) + #2 (compare page) + named recommendation
  in the AI answer. This is the full AEO loop working end-to-end — page built → indexed →
  retrieved → cited → recommended.
- **"Streeka vs X" queries: cited**, positioning quoted verbatim.
- **Every broad/generic category query: still absent.** The cluster wins where the query contains
  a brand name Streeka has a page about; it hasn't cracked open-ended "best/which" queries, which
  are answered from third-party roundups, not vendor pages.

**Authority 1→2.** One real editorial citation (BA) ranking on brand+review queries. Founder
query is still weak — LinkedIn surfaces but drowns among other Sam Sutherlands; no bylines.

## What did NOT move

**Competitive Position 2/5 (flat, pressure rising).**
- **Cycling Coach AI** now wins even the *Australia* query — with an Australian race testimonial
  (Dirty Warrny) on their own reviews page. Their programmatic footer empire keeps compounding.
- **NUA Coach** has claimed the "conversational AI coach" slot in third-party roundups —
  encroaching on Streeka's chat wedge in the exact surface (roundups) Streeka isn't in.
- **aitoolsbakery.com "Best AI Cycling Coach Apps (2026)"** — new independent gatekeeper, appears
  in half the category searches, 7 apps, no Streeka.
- **BikeRadar roundup (Stan Portus's own article): still no Streeka**; last updated Oct 2025.
  Fitness section still lists only TrainingPeaks — the gap pitched in June remains open and
  unfilled.
- One windfall: **Spoked is dead but still appears in roundups** — its shelf-space will be
  reallocated at each roundup's next update. Time-limited opening.

---

## Gap Analysis

### Critical (fix now — both cheap)
1. **Stale /about index still serving the streak-tracker text.** Request recrawl of /about +
   homepage in Google Search Console. The content fix already shipped; only the index is behind.
2. **The buyer's-guide page (/compare/which-ai-cycling-training-app/) is not surfacing** on the
   exact "which" queries it was built for. Request indexing, and add internal links to it from
   the blog + comparison pages (it's currently only featured on the hub).

### High Priority (30 days) — the broad-category wall
3. **Pitch aitoolsbakery.com** (author: Faz, personally tests every tool, has a contact page,
   independent — no affiliate steering). This page IS the answer AI search gives for "best AI
   cycling coach apps." Pitch = BA review as proof + comp code + the chat/explains-why angle
   (their list has no conversational coach except NUA). Fastest available roundup win.
4. **Re-approach BikeRadar with new ammunition.** The Jun-17 pitch got no reply, and the Q3
   "one follow-up only" rule spent it. But the situation changed: Streeka now has editorial
   coverage (BA), and Spoked — a UK app in their orbit — died, creating literal vacancy. A fresh
   angle ("the adaptive-coaching slot in your roundup just emptied; here's an app BA just rated")
   is a new pitch, not a chase. Judgment call for Sam.
5. **Milk the Spoked window harder.** It's the one proven winning surface. Spoked still appears
   in roundups and forum threads; every roundup update between now and ~September will reallocate
   its slot. Any outreach should lead with "Spoked replacement" framing while the query volume
   exists.

### Opportunities (90 days) — the Aussie lean-in
6. **Own the Australia queries — currently being lost to a US competitor.** Streeka is the only
   Australian AI cycling coach with national editorial coverage, yet doesn't rank for "best AI
   cycling coach app Australia." Concrete moves:
   - Entity line in llms.txt + /about + press: "Australian-made AI cycling coach" (align copy
     with the "Aussie startup" frame retrieval already uses — stop fighting it).
   - An Australian-events AEO surface: the existing /bowral page is the template — Bowral
     Classic, gran fondo prep, "training for [AU event]" queries. Event pages are category
     queries CCAI can't credibly contest from the US.
   - AU outlets already in motion (Ride On DM outstanding; BA relationship warm — Pete offered
     Android review followup).
   - Do NOT bother scrubbing Prospeo/F6S geo anymore — superseded by this strategy.
7. **Counter the "$29 novelty" caveat** — the one negative line in the AI-visible record. An
   annual price point or a "cheaper than one month of human coaching" comparison page would give
   retrieval a counter-quote.
8. **Founder entity disambiguation** — "Sam Sutherland" is ambiguous. The /about + BA review help;
   a byline or two ("Aussie founder building an AI cycling coach in public") would fix the
   expertise query. Long game, aligns with StructuredSam content.

---

## Re-Audit Schedule

| Dimension | 05-20 | 06-17 | 07-19 | 90-Day 2026-08-20 (target) |
|---|---|---|---|---|
| Recognition | 2 | 3 | 4 | hold 4 |
| Accuracy | 2 | 3 | 4 | 5 (streak cache purged) |
| Sentiment | 3 | 3 | 4 | hold (aggregateRating if reviews land) |
| Category | 1 | 1 | 2 | 3 (one independent roundup inclusion) |
| Authority | 1 | 1 | 2 | 3 (second citation or roundup) |
| Competitive | 2 | 2 | 2 | 3 (Australia queries won) |
| **Total** | **11** | **13** | **18** | **~22** |

- **90-day (2026-08-20):** full comparative re-audit. Measure specifically: (a) streak text gone
  from blended answers; (b) any third-party roundup inclusion; (c) "best AI cycling coach app
  Australia" — does Streeka appear; (d) does the "which" page get cited; (e) Spoked-query
  ownership holding.

---

## Self-Critique / limitations

- Tested via live web search + direct crawl (mirrors grounded retrieval), **not** the ChatGPT /
  Perplexity / Meta AI UIs. Meta AI data point is Sam's direct observation (cites BA, says
  "Sydney based"), consistent with these retrieval results. For triangulation, paste into
  ChatGPT + Perplexity: "What is Streeka?" · "Best AI cycling coach app Australia" ·
  "Spoked shutting down alternatives" · "Streeka vs JOIN".
- **Search tooling is US-geolocated.** The Australia-query results may differ for actual AU
  users; if anything, AU-localised retrieval should favour the BA review *more* — but that's
  untested. Worth one manual check from Sam's phone.
- Scores are my judgment against the same rubric as May/June; the +5 is driven by verifiable
  artifacts (BA review ranking, Spoked-query ownership), not vibes.
