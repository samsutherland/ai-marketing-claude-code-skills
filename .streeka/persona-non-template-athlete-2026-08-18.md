# Persona — The Non-Template Athlete

**Date:** 2026-08-18
**Status:** Working document. Not approved for customer-facing publication.
**Relates to:** `marketing-os/context.md` (primary persona), `.streeka/ConfidencePhilosophy.md`,
`.streeka/VoiceOfTheCyclistReddit.md` §8, `.streeka/positioning-2026-06-19.md`

---

## The short version

The persona table is **Streeka's own website copy fed back as research.** "Built for non-template
athletes" is already live on the homepage, and the psychology column is close to a verbatim lift
of the FAQ. So treat it as zero new information about the customer.

It is still worth keeping, for one reason: the name is the best short label anyone has put on the
thing that actually breaks trust in AI coaching, and that mechanism *is* independently evidenced —
in the Reddit research, in the SAMI chats, and in Tim Reyes's trial submission, which reached the
same conclusion from the outside.

**What to do with it:** stop treating it as a new audience to go find, and start using it as the
words for the audience already arriving. 91 new customers in 28 days became 23 subscriptions. The
non-template rider is not missing from the top of the funnel. They are churning out of the middle
of it, and this is language for that.

---

## Where the spiel came from — audit

| Claim in the table | Status | Source |
|---|---|---|
| "Non-template athlete" as a name | **Already live** | `streeka-site/src/pages/index.astro:491` — testimonials badge |
| "Too serious for casual apps / too messy for rigid plans" | **Already live, near-verbatim** | `faq.astro:12` — "too serious for generic fitness apps but your life is too messy for rigid training plans" |
| "Too ambitious to wing it" | **Already live** | `index.astro:492` — "For athletes too serious to wing it." |
| Trains 4–10 hrs/week | **Conflicts** | `context.md:43` says 6 to 10. Neither figure is sourced to data. Use the canonical one until someone measures it |
| 35–50 years old | **Unsupported** | No age data anywhere in the repo. Plausible, unverified, and not actionable — do not put it in a targeting brief as if it were measured |
| "Has a real job" | **Verified** | Core to the canonical persona; "desk-job cyclists who train seriously but are not professionals" |
| Tried TrainingPeaks / a coach / PDFs | **Verified as a pattern** | `context.md` switching dynamics; the comparison set is TrainingPeaks, JOIN, TrainerRoad, human coach |
| "Garmin adaptive" verdicts | **Verified, with a quote** | Tim, `VoiceOfTheCyclist.md`: *"Garmin has told me I'm 'loosing fitness' and to remedy this is need to 'de-stress' and focus on 'nutrition'…."* |
| "Too independent for a coach" | **Contradicted** | The evidence says they want a coach and can't justify the price. Reddit: *"It sounds like you want a coach"*; *"One good thing about a real live human is it can tell you things not to worry about."* `context.md` names cost as the barrier, not independence. **Delete this line.** |
| "This doesn't quite fit me" | **Verified as the mechanism**, though not as a quote | See below |

---

## The one load-bearing idea

From `VoiceOfTheCyclistReddit.md` §8, which remains the strongest single finding in the research:

> **The wedge against pure-AI coaching is "template, not me."** The moment a plan feels generic —
> like it's pattern-matching rather than actually responding to *this* rider — trust evaporates,
> even if the workouts themselves are reasonable.

Two things follow, and they are what make the persona useful rather than decorative.

**1. Trust collapses on feel, not on correctness.** A rider abandons a plan that is technically
right the moment it reads as generic. So the job is not to be more accurate. It is to be visibly
responsive to something only this rider said.

**2. Opacity breaks confidence faster than difficulty does.** Nobody in the corpus complains that
the workouts are too hard. They complain that they don't know why the number moved. This is
Streeka's existing pillar 2 (explainability), arrived at from the customer's side.

Same conclusion in the SAMI chats — *"Ok. Thanks Sami. I'm putting my trust in you."* — and in
Tim's trial research, which concluded every high-intent buyer "has already been burned by
something."

---

## The persona, rewritten so it can be used

Demographics are not the useful part. The trigger moment is.

**Who:** A rider who is competent enough to know when advice is generic, and busy enough that a
clean training week is the exception. Trains around 6–10 hours in a good week. Has a named goal —
usually an event, sometimes a number — and a life that does not respect it.

**What they've already done:** Bought or downloaded a structured plan. Followed it for two or
three weeks. Missed a session for a completely ordinary reason. Then found the plan had no
opinion about what to do next.

**The moment they become reachable:** Not when they're looking for an app. When a plan, a coach,
or a watch tells them something about themselves that they know isn't true. *"There's no way I
did 5000m of climbing!!"* *"That's quite low. I know for a fact I can ride at 220 watts for
hours."* That is the moment the current thing stops being theirs.

**What they're actually buying:** Permission to believe they're doing the right thing. Not a
workout library. `ConfidencePhilosophy.md` already says this; the persona just says who feels it
most sharply.

**What loses them:** Anything that reads as a template. Including — and this is the trap — copy
that congratulates them on being unusual. A rider who has been burned by generic advice does not
trust a page that says "you're not like other riders." They trust a page that demonstrates it by
being specific about something.

---

## Usable output

### Words

**Use:** doesn't fit, generic, template, off the shelf, one size, "what now", plain language,
tells you why, made for the week you actually got, your own data.

**Never use:** "non-template athlete" as a phrase spoken *to* a rider. Nobody self-describes that
way, and it is a category label — exactly the thing this persona flinches at. Keep it internal
and as the existing homepage badge, where it's a claim the page can earn. Do not push it further.

**Also never:** talk to SAMI / voice (text chat only), Strava (Garmin and Wahoo only), "adaptive
training" as the lead differentiator (retired 2026-06-19), or "no data".

### Reel openers — for Sam to camera, which is the format that actually acquires

Not for the automated line. These need a real person or they don't do the job
(`learnings.md`, 2026-08-09).

1. "Every plan I've ever bought assumed a week I've never actually had."
2. "I'm not a beginner and I'm not a pro. Almost every training app is built for one of those two."
3. "Nobody quits a training plan because it's too hard. They quit in week three, because Tuesday didn't happen and the plan had nothing to say about it."
4. "My watch told me I was losing fitness and to de-stress. Thanks. That's not coaching, that's a horoscope."
5. "The moment a plan feels like a template, you stop trusting it — even when it's right."

Number 4 is the closest to a customer's actual words and the most defensible. Number 5 is the
thesis but the least visual; it's a caption, not an opener.

### The trial emails — highest leverage, because this is where the leak is

The gap is 91 new customers against 23 subscriptions. Three beats, each built on being
specifically un-generic rather than saying so:

- **Day 1 — ask, don't prescribe.** One question no template asks: what's the goal, and what's the
  thing about your week that ruins plans. "Tell SAMI the constraint you'd normally have to hide
  from a training plan."
- **Day 3, after the first ride is in** — the proof beat. Point at one thing the rider actually
  rode and what it changed. Real data in, plain-language reasoning out. This is the single moment
  the product can prove "not a template," and it should not be spent on a feature tour.
- **Day 10** — the honest one. Nothing recovered, no urgency theatre: what did SAMI tell you this
  fortnight that you couldn't have got from your watch? If the answer is nothing, that's worth
  knowing too.

### Onboarding — for the change already in progress

One recommendation, no more: the first session has to visibly respond to something the rider typed,
not something it inferred. A plan that appears fully formed before they've said anything reads as a
template no matter how good it is.

### Homepage

The badge "Built for non-template athletes" currently sits above the testimonials with nothing
explaining it. It is an unearned claim in the one place the page has actual proof. Either give it
one line of substance underneath, or let the testimonials carry it and drop the badge.

### Objections

- *"Isn't this just another AI plan generator?"* — Say what it does differently in mechanism, not
  adjective: it reads what you actually rode off your Garmin or Wahoo, and when it changes
  something it tells you why in plain language. Do not claim adaptation is unique. It isn't.
- *"Why should I trust an algorithm with my training?"* — Reddit's answer, not ours: trust is
  earned by prediction and explanation, never by branding. The honest line is that it explains
  every call so the rider can check it, and that they keep the override.
- *"$29 a month for an app"* — The comparison is a human coach, not a fitness app. Verify live
  pricing before publishing.

---

## Conflicts to resolve

1. **6–10 vs 4–10 hours.** `context.md` is canonical. Neither is measured. Low stakes, but don't
   let two numbers circulate.
2. **The live site is a positioning generation behind.** `faq.astro:6` still opens "Streeka is an
   adaptive training app for endurance athletes" — adaptive was retired as the lead on 2026-06-19,
   and "endurance athletes more broadly" is broader than the cyclists-first position in
   `context.md`. Flagged, not fixed. Any site copy change is a positioning change and needs Sam.
3. **This is not a new persona.** It is the canonical primary persona with a sharper name and a
   trigger moment. If it's adopted, it amends the existing persona in `context.md` — it does not
   sit beside it. That edit is not made here and needs approval.

## What would prove or kill it

Falsifiable, cheap, and worth more than another content angle: if "template, not me" is the real
trust mechanism, then the day-3 proof email should out-convert a feature-tour email on trial-to-paid.
That is measurable in RevenueCat and needs no new instrumentation. If it doesn't move, the idea is
a nice frame and nothing more.

## Approval needed

- Nothing here is published. Reel openers, emails, and site copy all need Sam before they go out.
- Amending the persona in `marketing-os/context.md` needs Sam.
