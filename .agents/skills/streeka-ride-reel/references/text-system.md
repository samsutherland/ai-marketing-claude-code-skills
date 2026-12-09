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
| `transform` | stored: `{centerX: 0.5, centerY: 0.15, width: 0.86, height: 0.26}` · via `add_texts`: `{x: 0.06, y: 0.15}` — see "Authoring through `add_texts`" |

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
| `transform` | stored: `{centerX: 0.5, centerY: 0.30, width: 0.86, height: 0.13}` · via `add_texts`: `{x: 0.06, y: 0.34}` — **0.30 collides with a two-line hero**, see below |

**Height 0.08 fits exactly one line. Two lines need 0.13.** This is the most common clip.
(Heights apply to stored geometry and to hand-edits in the app. Text created through `add_texts`
auto-fits and has no height to set — see "Authoring through `add_texts`".)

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

Count the characters before you write the `\n`. Support text at 42 wraps at ~22 characters.
When the box has a pinned `height: 0.13` it holds two lines and support can be left to wrap; when
it is auto-fitting, it cannot — see below.

## Authoring through `add_texts` — what the MCP tool actually exposes

Everything above was extracted from a saved `project.json`, where a text box stores
`centerX/centerY/width/height`. **The `add_texts` and `update_text` MCP tools do not take `width`
or `height`.** Their `transform` is `{x, y, rotation, rotationX, rotationY}` and the box always
auto-fits its content. Measured 2026-08-23 on the EZ McCarrs build.

Five consequences. The second is the one that will bite you.

**1. `x` is the left edge, not the centre.** For `alignment: left`, `transform.x` is the box's left
edge, so `x: 0.06` reproduces the reference's x≈62px start. Passing `x: 0.5` shoves left-aligned
text into the right half of the frame.

**2. You cannot clip a box, but you can still lose the layout — to wrap.** Nothing is pinned, so
the height table does not apply and there is no silent truncation. What happens instead is that
over-long content gains a line and the auto-fit box grows **upward**, into the hero tier. There is
no error. The symptom is a support line sitting on the hero's last word.

**Measured wrap point for `AtkinsonHyperlegible-Bold` at 42pt: 24 characters holds, 25 wraps.**

| Content | Chars | Result |
|---|---:|---|
| `ready to train hard next` | 24 | held |
| `the inter ride would've` | 23 | held |
| `sunday. one mate. two` | 21 | wrapped at the next word |
| `saturday. the advanced bunch.` | 29 | wrapped after "advanced" |

Treat 24 as a hard budget, count before you write, and put **every** break in yourself with `\n`.
Never let a support line wrap on its own.

**3. Support belongs at `y: 0.34`, not `0.30`.** Measured off a 1080×1920 export: a two-line hero
at `y: 0.15` and 118pt occupies **y 0.056–0.24**, so a support block centred at 0.30 starts exactly
where the hero ends, and a three-line one overlaps it outright. `y: 0.34` clears a two-line hero
with room for three lines of support.

| Tier | `add_texts` transform | Occupies (measured) |
|---|---|---|
| hero, 1 line | `{x: 0.06, y: 0.15}` | 0.104–0.196 |
| hero, 2 lines | `{x: 0.06, y: 0.15}` | 0.056–0.24 |
| support, 1–3 lines | `{x: 0.06, y: 0.34}` | 0.28–0.40 |

Keep both `y` values fixed across every card in a reel. Fixed position is what the eye locks onto —
the same reason the three-row variant's hero row never moves.

**4. Set `animation: "off"` explicitly** on every entry, for the reason given in the word-caption
section below: presets run `perWordFrames: 6` and short clips never finish animating in.

**5. Changing `content` still re-runs auto-fit**, so pass `transform` in the *same* `update_text`
call rather than a follow-up. Doing that throughout the EZ McCarrs build is why the box-clipping
gotcha at the bottom of this file never bit.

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

## The other system — word captions + a standing header

**This is a different look from everything above, and it is the right one for talking-to-camera
explainers where the words are the content.** The two-tier system exists because on a ride reel
the picture does the work and text is punctuation. On a post-it-wall or desk-piece-to-camera,
the viewer is following an argument, and every word needs to be on screen.

Extracted 2026-08-15 from four reference posts Sam collected in `~/Downloads/captionexamples`
(Road to Bowral weeks 2 and 3, the night ride, and the "13 Weeks Until Bowral" desk piece).
**Two of the four carry a "Made with Edits" badge** — the series has historically been captioned
in Instagram's Edits app, not Palmier. What follows reproduces that look in Palmier.

### Word captions

`add_captions` with `maxWords: 1`. One word at a time, replacing in place.

| Property | Value |
|---|---|
| `fontName` | **`SpaceGrotesk-Bold`** — the brand face. Installed; confirm in Font Book. Do not substitute. |
| `fontSize` | 62 (on a 2160×3840 canvas — **halve it for a 1080×1920 project**) |
| `bold` | true |
| `fontCase` | `mixed` |
| `color` | `#FFFFFF` — pure white here, **not** the `#F5EFE6` of the two-tier system |
| `alignment` | `center` |
| `outline` | **`{enabled: false}`** — captions carry no border |
| `shadow` | **`{enabled: false}`** — nothing in this system has a shadow |
| `transform` | `{centerX: 0.5, centerY: 0.88}` — size auto-fits per word |
| `animation` | **`off`** |

**Border on titles, no border on captions. No shadow on anything.** That split is the system;
getting it wrong is what made the 2026-08-15 first pass look generic.

**The white-background caveat.** Borderless white captions rely on the footage being darker than
the text — which is true of every reference post (night ride, dark jersey, dark desk). On a
white-wall shoot they sit close to the legibility floor and Instagram's compression will not
help. Shoot against something darker, or expect to argue about it.

**`animation: off` is not a style preference, it is a correctness requirement.** Every animated
preset runs `perWordFrames: 6`. At `maxWords: 1` a large share of caption clips are 2–7 frames
long — "a" and "going" came out at 2 frames each on a normal-paced 63-second read — so short
words never finish animating in and render as blank frames. Two of the first three frames
sampled on the 2026-08-15 build looked empty for exactly this reason. The caption clips
themselves are contiguous; the animation was eating them.

The corollary stands whatever you do: at one word per clip, function words flash for under a
tenth of a second. That is inherent to the format and it is what the reference posts do.

### Sizing, the only number that matters

`fontSize` renders at roughly **2× the number on a 2160-wide canvas**. A first pass at 150
produced a word spanning 75% of frame width against ~28% in the reference posts. 62 lands on
28%. If a project is 1080 wide, start at 31.

### Placement against a busy frame

`centerY: 0.88`, not the 0.78 the reference posts appear to use. Those framed Sam against a wall
or a desk with nothing to protect. A post-it wall fills the centre of frame to about `y 0.85`,
and captions at 0.78 sat directly on the bottom row of notes — the row being talked about at
that moment. **Measure where the content actually ends before picking a value**, and put the
captions in the empty strip beneath it.

### The standing header

Streeka × Pastries lockup with "Road to Bowral" beneath it. **Assets live in `.streeka/assets/`:**
`logo_green_transparentbg.png` (1521×303, alpha) and `pastrieslogos/8.png` (1893×1331, alpha —
the tan-filled croissant; the other numbered files in that folder are opaque-white variants and
are the wrong ones). Only use the lockup when the post is actually a Pastries collab.

Build the lockup and its placement as **one full-frame transparent PNG** and drop it on the
timeline as a plain image clip. That beats positioning two image clips with transforms, and it
sidesteps text auto-fit entirely. Both logos equal width, croissant ~3.5× taller, a dark `x`
between at ~70pt. `.streeka/assets/overlay-header-postits-v5.png` is the working example.

**Do every resize before any effect.** A keyline dilated on the 1521px original and then scaled
to 400px turns to mush. Compute final pixel sizes first, resize, then dilate.

Title text beneath, as a normal text clip:

| Property | Value |
|---|---|
| `fontName` | `SpaceGrotesk-Bold`, `fontSize` 34, `bold`, `fontCase: mixed` |
| `alignment` | `center` |
| `color` / `outline` | `#FFFFFF` with `{enabled: true, color: "#000000", width: 4}` |
| `shadow` | `{enabled: false}` |

**The header is centred at the top. It is not placed per-shoot.** Measured off the reference
posts: lockup spans **x 0.19–0.81** (0.61 wide) at **centerY 0.165**, title text centred beneath
at **centerY 0.26**. Both `centerX 0.5`.

**It overlaps whatever is behind it, and that is correct.** Every reference post puts the lockup
straight over Sam's head or the room. Do not hunt for an empty corner to tuck it into — a header
shoved top-left or top-right to dodge the subject looks wrong, and hedging around the composition
wasted four passes on the 2026-08-15 build before Sam said to just centre it. Centre it.

The green wordmark is light against a bright wall. At the full 0.61 lockup width it reads well
enough; do not add a keyline or a shadow to compensate.

**Break the line yourself with `\n` and budget double the height you think you need.** "Road to
Bowral" at 40pt in `width: 0.5, height: 0.10` rendered as "Road to" — the wrap fell outside the
box and the second word vanished with no error. This is the same box-clipping failure documented
below, and it caught this build too.

### End cards

Permitted on this format — see the note at the bottom of this file, which forbids *CTA* end
cards. A date or a countdown is a checkable fact, not a call to action.

The end card is the completed board held still. Build it from a plate captured with
`capture_frame` using **`mediaRef` + `sourceSeconds`, never `timelineFrame`** — a timeline
capture composites the caption track and bakes whatever word was on screen into the still. That
happened on this build: the plate arrived with "hard." burned into it and the live end-card text
sitting on top. Passing the asset's `durationSeconds` grabs the final source frame, which on a
board piece is usually the finished board with nobody in it — the frame people screenshot.

Hold it ~60 frames. Card text centred in the strip below the board, `fontSize` 44.

Reference build: `.streeka/draft-reel-race-vs-fondo-postits-2026-08-15.md`.

## What reads as cheap

Every one of these was in the first attempt at the WHRR reel, and together they made it look
auto-generated:

- Roboto Condensed instead of Barlow Condensed Black
- Pure `#FFFFFF` instead of `#F5EFE6`
- Centred instead of left aligned
- Zero tracking instead of −3
- A hard, zero-blur shadow instead of blur 16 at 85%
- Under about 100pt

## `update_text` cannot retime a clip

Its schema has no `startFrame` or `endFrame` — it patches content, style and transform only. To
move or shorten a text card you must `remove_clips` it and `add_texts` again with the new frames,
restating the full style. Plan trims that touch text with that in mind. Measured 2026-08-25 on the
Mossy Hills build, where shortening the final beat meant rebuilding both of its cards.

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

The Streeka name or logo, a trial URL, "link in bio", or a CTA end card. StructuredSam is the
founder account and the series has never carried a CTA. Everything on screen should be a fact
that can be checked against a file.

A card carrying only a date or a countdown ("9 Weeks Until Bowral") is a fact, not a CTA, and is
fine — the series already uses that device. The prohibition is on asking the viewer for
something.
