# Streeka Marketing Context

**Status:** Canonical, vendor-neutral context  
**Last updated:** 2026-07-20

Use this file for durable product, audience, positioning, voice, and accuracy context. Put changing priorities and campaign status in `state.md`, not here.

## Product Overview

**One-liner:** An AI cycling coach you chat with that explains why your training changes.

**What it does:** Streeka is an AI training platform for recreational cyclists with ambitious goals and unpredictable lives. Its coach, SAMI, reads training data, helps shape plans, responds in text chat, and explains why training decisions change.

**Product category:** AI cycling coach / cycling training app

**Product type:** Consumer subscription app

**Business model:** Monthly subscription with a two-week free trial

- Platforms: iOS and Android
- Current documented pricing: USD $14/month and AUD $29/month, location-aware
- Founder: Sam Sutherland, who built Streeka for his own training problem and remains its first user

Verify live pricing before customer-facing publication.

## Target Audience

Desk-job cyclists who train seriously but are not professionals.

**Target customer type:** Individual recreational cyclists balancing structured training with work and family.

**Decision-maker:** The rider is usually the user, champion, decision maker, and financial buyer.

**Primary use case:** Know what to do next when completed training, fatigue, missed sessions, or changing availability make the original plan unreliable.

**Jobs to be done:**

- Build toward a named event or performance goal with limited weekly time
- Interpret completed training and understand the next useful action
- Adapt a training week without guilt, guesswork, or a wall of unexplained metrics
- Gain confidence that a realistic plan is still moving them forward

They typically train about 6 to 10 hours per week and compare Streeka with TrainingPeaks, JOIN, TrainerRoad, Cycling Coach AI, a human coach, generic plans, or self-coaching.

Runners are secondary. Do not broaden into triathlon or swimming unless the user explicitly changes the strategy.

## Personas

### Primary persona: serious desk-job cyclist

- **Role:** User, champion, decision maker, and financial buyer
- **Cares about:** confidence, improvement, using limited time well, and arriving prepared for an event or group ride
- **Challenge:** the plan assumes more certainty, recovery, and time than their life provides
- **Value promised:** a coach that understands completed riding, adjusts the plan, and explains the reasoning

### Influence persona: cycling peer or club member

- **Role:** Recommender and social proof source
- **Cares about:** credibility, belonging, useful tools, and whether an app survives real riding conditions
- **Challenge:** distrust of generic fitness claims and over-polished AI marketing
- **Value promised:** an honest, cyclist-built system they can recommend without overselling it

## Problems & Pain Points

**Core problem:** The rider does not lack training information. They lack certainty about what the information means and what to do when reality breaks the plan.

**Why alternatives fall short:**

- Static plans cannot respond when sessions move or disappear
- Data platforms surface numbers without always providing an understandable decision
- Generic AI starts cold, lacks durable athlete context, or cannot act on the training plan
- A human coach can solve this but may cost more than the rider wants to spend

**What it costs them:** wasted training time, inconsistent weeks, event anxiety, loss of confidence, and the risk of doing too much or abandoning structure entirely.

**Emotional tension:** Serious riders fear getting dropped, wasting their limited hours, trusting bad data, or discovering too late that they were not prepared.

## Positioning

### Lead position

> An AI cycling coach you can actually chat with that tells you why.

### Supporting promise

Streeka rebuilds the plan when work, family, fatigue, or a bad week gets in the way, and explains every decision so the rider is not left guessing or decoding a wall of numbers.

### Ranked pillars

1. Conversation: the rider chats with the coach instead of operating a dashboard alone.
2. Explainability: it explains why a plan or session changed.
3. Real-life adaptation: it handles disruption as normal, not exceptional.

Conversation and explainability are the defensible lead. Real-life adaptation remains important support but is no longer the primary differentiator.

## Differentiation

**Key differentiators:** persistent athlete and plan context, a conversational interface, explainable coaching decisions, and the ability to adjust the actual plan rather than merely discuss an isolated activity.

**How Streeka works differently:** it combines real training data with a continuing coaching conversation and turns that reasoning into plan decisions.

**Why customers choose it:** they want more guidance and action than a data dashboard or generic AI conversation, without the price of a human coach.

## Product Accuracy Constraints

- Say **chat with SAMI**, not talk to, speak to, or voice coach. The iOS experience is text chat only.
- Streeka connects directly to Garmin and Wahoo. It does not currently connect directly to Strava.
- Do not claim Streeka avoids data. The useful distinction is: real data in, understandable coaching reasoning out.
- **Streeka does not require an FTP test. It reads threshold from the rides the athlete already does.**
  Confirmed by Sam 2026-08-23 when the claim was queried before publication, and now live on
  @streeka.cc. Recorded here because two existing documents read the other way and will otherwise
  keep re-raising it: the site's AI guide says SAMI "knows your FTP", which is about what SAMI has
  access to, not where the number came from; and `.streeka/draft-reel-advanced-bunch-ftp-2026-08-08.md`
  says a specific 278 W figure came from intervals.icu "not Streeka", which is true of that one
  number in that one reel and is not a statement about the product's capability.
- Do not call generic adaptation unique. Competitors also claim to rebuild plans around life.
- Verify integrations and competitor capabilities before publishing comparative claims.

## Objections & Anti-Personas

### Objection: AUD $29/month feels expensive for an app

**Response:** Compare the ongoing coaching utility with generic fitness apps and human coaching, but do not dismiss the concern or invent savings. Verify current pricing and packaging first.

### Objection: AI coaching is a black box

**Response:** Lead with the fact that Streeka explains why a decision changed and distinguish known evidence from uncertainty.

### Objection: My device data is wrong or incomplete

**Response:** Be honest about supported integrations and missing evidence. Do not imply confidence the system does not have.

**Anti-persona:** A rider seeking voice interaction, direct Strava connection, professional team support, or a fixed plan they never intend to discuss or adjust is not currently the best fit.

## Switching Dynamics

**Push:** missed sessions, unexplained device verdicts, rigid plans, information overload, and the feeling of being left to interpret everything alone.

**Pull:** a coach they can chat with, understandable reasons, real-life adaptation, lower cost than a human coach, and evidence from another rider or trusted publication.

**Habit:** existing Garmin, TrainingPeaks, JOIN, spreadsheet, coach, or self-coaching workflows already contain history and feel familiar.

**Anxiety:** trusting AI with training, losing historical context, paying for a novelty, unsupported devices, or receiving confident advice from incomplete data.

## Customer Language

The following is **verbatim** or lightly normalised language from Streeka customer and cycling-community conversations:

- "What now?"
- "Lock it in"
- "Cooked"
- "Getting dropped"
- "My week went south"
- "I'm putting my trust in you"
- "Just sort it out"
- "A sub-optimal plan with 100% commitment beats a perfect plan you don't stick to"

**Words to use:** chat, explains why, what now, confidence, real week, lock it in, cooked, getting dropped, plain language.

**Words to avoid:** voice coach, talk to SAMI, no data, adaptive training as a unique claim, optimise your journey, elite science for everyone.

Use cycling language naturally. Do not pile jargon into general copy merely to sound credible.

## Brand Voice

**Tone:** Direct, dry, grounded, and occasionally wry.

**Communication style:** Start in the action, use concrete detail, and explain without lecturing.

**Brand personality:** Cyclist-built, honest, calm, specific, and quietly self-deprecating.

Do:

- Start in the action rather than with a warm-up paragraph
- Use concrete events, numbers, and physical detail
- Admit imperfections without turning them into performed vulnerability
- Deliver the punchline as a wry aside
- Respect the rider's aspiration while challenging unsuitable methods

Do not:

- Use corporate vocabulary such as leverage, utilise, or optimise in customer copy
- Use filler openings such as "I'm excited to share"
- Use ungrounded superlatives
- Use rhetorical-question-then-answer constructions by default
- Turn every story into a motivational journey
- Mock amateur riders for wanting to feel like professionals

## Style Guide

- **Grammar:** Prefer active voice, short paragraphs, and concrete nouns and verbs.
- **Capitalization:** Use Streeka, SAMI, Garmin, Wahoo, TrainingPeaks, JOIN, and Strava exactly as shown.
- **Formatting:** Use headings and bullets only when they improve scanning. Avoid dense walls of copy and overusing em dashes.
- **Terminology:** Say rider or cyclist, plan, session, completed ride, and chat. Use workout when the customer context uses it.
- **Claims:** Attach numbers and superlatives to a source, date, or observable result.

## Competitive Landscape

**Direct competitors:** JOIN, TrainerRoad, Cycling Coach AI, NUA Coach, and other adaptive or AI cycling coaches.

**Secondary competitors:** TrainingPeaks plus a coach, generic fitness apps, and general AI connected to activity data.

**Indirect competitors:** a static plan, spreadsheet, self-coaching, club advice, or no structured training.

Competitor frame:

- TrainingPeaks: powerful data and planning infrastructure that often leaves the athlete or coach to interpret it
- JOIN: plan-led alternative, historically framed as less conversational
- TrainerRoad: performance and progression-led system
- Cycling Coach AI and similar products: increasingly claim real-life adaptation, so do not rely on adaptation alone
- Human coach: highest-touch alternative, but usually more expensive
- Status quo: generic plan, spreadsheet, self-coaching, or no structure

Use gracious comparisons. Attack the unsuitable premise or workflow, not the people or products.

## Proof Points

### Metrics

- Bicycling Australia published a positive review on 2026-07-13, describing Streeka as genuinely useful and better than generic fitness apps while cheaper than a human coach.
- AI discoverability improved from 11/30 on 2026-05-20 to 18/30 on 2026-07-19.
- A broad-pain Instagram reel connected to the self-coached cyclist funnel reached about 127,000 views.
- A narrower AI-prompts reel reached about 4,094 views and produced about 90 prompt comments but only four follows.

### Customers and testimonials

- Named customer proof currently includes Rus, Stephen, and Kim.
- Verbatim testimonial themes include greater confidence, trusting SAMI, and finding the app genuinely useful.
- Use the exact approved testimonial source before publishing a quotation.

Verify live review counts, users, pricing, and conversion metrics before citing them publicly.

## Content & SEO

**Target keyword and topic clusters:** AI cycling coach, cycling training around a full-time job, missed cycling workouts, training plan that adapts, TrainingPeaks alternatives, JOIN alternatives, cycling event preparation, and Australian cycling events.

**Internal link priorities:** homepage, `/about`, `/press`, comparison hub and buyer's guide, relevant competitor comparison pages, Bowral/event pages, and lead-magnet landing pages.

**Content preference:** Use customer pain and current cycling news to earn attention, then connect the story to conversation, explainability, proof, and a relevant next action.

## Goals

**Business goal:** Grow trial starts that become paid users without diluting the cyclists-first position.

**Primary conversion action:** Start the two-week Streeka trial.

Reach, comments, followers, citations, and email signups are intermediate signals, not the final outcome.

## Authoritative Sources

Use these for deeper detail when relevant:

- `.streeka/positioning-2026-06-19.md`
- `.streeka/voice-guide-sam-sutherland.md`
- `.streeka/VoiceOfTheCyclist.md`
- `.streeka/ConfidencePhilosophy.md`
- `.streeka/streeka-features-list.md`
- `.streeka/ai-discoverability-reaudit-2026-07-19.md`
- `.streeka/session-notes.md`

