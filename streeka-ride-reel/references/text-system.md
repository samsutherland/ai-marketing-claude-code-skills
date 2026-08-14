# StructuredSam On-Screen Text System

Extracted 2026-08-10 from `~/Documents/Palmier Pro/Untitled Project.palmier/project.json` —
the 2026-08-08 advanced-bunch reel, which is the reference implementation. Reference examples
Sam collected are in `.streeka/example OST/`.

**This is a two-tier, hand-placed system. It is not a caption track.** Big words in the frame's
negative space, a smaller line carrying the detail, and long stretches with no text at all.

## Tier 1 — hero

Two or three words. A statement, not a sentence.

| Property | Value |
|---|---|
| `fontName` | `BarlowCondensed-Black` |
| `fontSize` | 115–125 |
| `bold` | true |
| `fontCase` | `uppercase` |
| `color` | `#F5EFE6` — warm off-white, **never** pure white |
| `alignment` | `left` |
| `tracking` | −3 |
| `lineSpacing` | −25 |
| `outline` | `{enabled: false}` |
| `shadow` | `{enabled: true, color: "#000000", offset: {x: 0, y: 8}, blur: 16, opacity: 0.85}` |
| `transform` | `{centerX: 0.5, centerY: 0.15, width: 0.86, height: 0.26}` |

Height 0.26 fits two lines, 0.42 fits three. Use `\n` to control the break rather than letting
it wrap.

## Tier 2 — support

Carries the detail the hero line drops. Sits below it.

| Property | Value |
|---|---|
| `fontName` | `AtkinsonHyperlegible-Bold` |
| `fontSize` | 42 |
| `bold` | true |
| `fontCase` | `lowercase` |
| `color` | `#F5EFE6` |
| `alignment` | `left` |
| `outline` | `{enabled: false}` |
| `shadow` | `{enabled: true, color: "#000000", offset: {x: 0, y: 4}, blur: 20, opacity: 0.6}` |
| `transform` | `{centerX: 0.5, centerY: 0.30, width: 0.86, height: 0.13}` |

**Height 0.08 fits exactly one line. Two lines need 0.13.** This is the most common clip.

## Put the tiers on separate tracks

Hero and support overlap in time. Clips on the same track are sequential — an overlap trims the
earlier clip. Two `add_texts` calls, each omitting `trackIndex`, creates a track per tier.

## The measured line width — `width: 0.86` is not what you get

The usable line is **~750 px**, not 0.86 × 1080. Text runs from x≈62 to x≈712. Anything longer
wraps to an extra line, and if the box height was sized for the line count you *wrote*, the
extra line is clipped silently.

Character budgets for `BarlowCondensed-Black` at this width, measured 2026-08-12:

| `fontSize` | Max chars per line |
|---:|---:|
| 105 | 11 |
| 112 | 11 |
| 118 | 10 |
| 125 | 9 |

Count the characters before you write the `\n`. Support text at 42 wraps at ~22 characters and
`height: 0.13` holds two lines, so support can be left to wrap.

## Variant — the three-row caption track

Use when Sam asks for **all** the words on screen. Same fonts, same colours, same shadows; the
difference is that the sparse two-tier layout becomes a fixed three-row block that every word
passes through, top to bottom, in spoken order.

| Row | Purpose | Transform |
|---|---|---|
| supA | the run-up to the emphasis word | `{centerX: 0.5, centerY: 0.20, width: 0.86, height: 0.13}` |
| hero | the emphasis word | 1 line `{centerY: 0.375, height: 0.20}` · 2 lines `{centerY: 0.41, height: 0.30}` · 3 lines `{centerY: 0.42, height: 0.42}` |
| supB | the clause's tail, when it continues past the emphasis word | `{centerX: 0.5, centerY: 0.585, width: 0.86, height: 0.13}` |

Three tracks, one per row. supB is rare — two clips in a 25-second reel — and exists only so
reading order stays top-to-bottom when the punch word lands mid-clause ("…SUGAR / for this
session").

Rules that make it read as designed rather than transcribed:

- **The hero row never moves.** Fixed position is what the eye locks onto. Resist nudging it
  per shot, even when the subject is behind it.
- **Cut on the spoken word.** Each clip starts on its first word's frame from `get_transcript`.
- **A card can be hero-only.** Punch lines that open a sentence ("MOSMAN HILLS") need no supA.
- Heights here are one step larger than the sparse system's (0.30 vs 0.26 for two lines) —
  margin against an unexpected wrap, since a full track has far more clips to get wrong.

Reference build: `.streeka/draft-reel-mossy-no-fuel-2026-08-11.md`, v2 — 98 words, 29 text
clips, 25 seconds.

## What reads as cheap

Every one of these was in the first attempt at the WHRR reel, and together they made it look
auto-generated:

- Roboto Condensed instead of Barlow Condensed Black
- Pure `#FFFFFF` instead of `#F5EFE6`
- Centred instead of left aligned
- Zero tracking instead of −3
- A hard, zero-blur shadow instead of blur 16 at 85%
- Under about 100pt

## The box-clipping gotcha

Setting `transform` geometry pins the text box. **Any later call that changes `content` re-runs
auto-fit and silently discards that geometry** — it re-centres and resizes the box. There is no
error. The symptom is a missing last word or a missing second line.

Rules:

1. Re-apply `transform` in, or immediately after, every call that changes `content`.
2. Never trust the returned transform — read it. If `centerX` came back as something like
   `0.526`, auto-fit has run and the box is no longer yours.
3. Verify every text clip with `capture_frame`. The one that clips is never the one you expect.

## Do not put on screen

The Streeka name or logo, a trial URL, "link in bio", or an end card. StructuredSam is the
founder account and the series has never carried a CTA. Everything on screen should be a fact
that can be checked against a file.
