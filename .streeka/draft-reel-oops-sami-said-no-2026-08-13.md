# Reel — "Oops" (SAMI said no)

Date: 2026-08-13
Account: StructuredSam
Source: `~/Downloads/pastries`
Export: `~/Desktop/streeka-oops-sami-said-no-v2.mp4` (14.5s, 1080x1920, 24fps) — v2 is current
Project: `~/Documents/Palmier Pro/Streeka - Oops (SAMI said no).palmier`

## Facts as supplied

From the screen recording (`ScreenRecording_08-13-2026 8.MP4`, 116.6s, timestamped 07:59–08:00):

- Sam to SAMI: *"I obviously missed Wednesdays key session. I'll go hard today, Thursday if that works"*
- SAMI: *"No — today should not be the hard day."*
- SAMI's reasoning, verbatim: Wednesday was the main threshold session and it was missed;
  Thursday is a low-cost recovery spin; Friday an aerobic ride with a few surges;
  Saturday/Sunday the big endurance days. *"If you go hard today, you'd be putting a hard
  session on top of a week that is already meant to build toward a big Saturday. That's the
  wrong trade-off."*
- SAMI's bottom line: *"You didn't just miss a session; you missed the week's quality slot …
  the smartest move is to stay easy today and protect the rest of the week."*

From the PR screenshots (taken 18:47):

- `IMG_8124.jpg` — "Your fastest 10 miles in 2026!" ▼33s
- `IMG_8125.jpg` — "CP 5 lap TT" — 18.92 km, 27:50, 40.8 km/h, 228 W ★

## Accuracy flags

1. **"Fastest 120 miles" → it is 10 miles.** The brief said 120; the screenshot says
   *"Your fastest 10 miles in 2026!"* with a 33s improvement. Built with the real screenshot.
2. **Chronology is reversed in the cut. Resolved 2026-08-13 — Sam's call: play it as asked-first.**
   File timestamps say the ride was 06:11–06:54 and the SAMI conversation was 07:59–08:00, so
   Sam rode hard *first*, then asked. The reel plays ask → refused → did it anyway.

   Nothing on screen contradicts the asked-first reading, which is why this is a safe call
   rather than a risky one:
   - Sam's own message is future tense — *"I'll go hard today, Thursday if that works"* — which
     reads naturally as asking beforehand.
   - The chat card crop (`crop=1290:1285:0:275`) removes the status bar, so the 07:59 clock
     never appears in frame.
   - The PR cards carry no timestamps.

   Everything shown is real: the conversation, SAMI's reasoning, the PRs. Only the implied
   sequence is compressed. Keep the crop as-is on any re-edit — restoring the status bar would
   put the contradiction back on screen.
3. **The typed on-screen question is a condensation.** On screen Sam types *"hey SAMI / can I
   go hard today?"*; the real message was longer. The real message is shown verbatim in the
   screenshot two seconds later, so nothing is misrepresented — but it is a stylisation.
4. **PRs are attributed to this ride by inference,** not by evidence. The screenshots were
   taken at 18:47 on the same day and the ride was that morning; not verified against Strava.
5. Not verified: whether the Wednesday session was actually missed, or what the week's plan was
   beyond what SAMI states in the screenshot.

## Clip inventory

All four sources decode PORTRAIT (rotation −90 on the .MOVs); scale-only, no crop.

| # | File | Dur | Content | Used |
|---|------|-----|---------|------|
| 01 | ScreenRecording_08-13-2026 8.MP4 | 116.6s | SAMI chat. Static and fully legible 30–36s: green question bubble directly above "No — today should not be the hard day." | **Yes** — single frame at t=33 |
| 02 | IMG_8111 2.MOV | 8.6s | Pre-dawn, group standing at the meet point, lights on | No — held in reserve as a cold open |
| 03 | IMG_8112 2.MOV | 15.2s | Bunch riding at dawn. Usable at 1–4s (group from behind) and 12–15s (riders alongside). **5–11s is unusable** — camera inverts mid-clip | **Yes** — two segments |
| 04 | IMG_8113 2.MOV | 30.6s | Daylight, selfie-stick to camera 8–20s (the strongest footage on the shoot), empty road/bike path 21–30s | **Yes** — two segments |

Roughly a third of 03 points at the road surface, as expected.

## Cut table (24fps, 348 frames)

| Frames | Time | Picture | On screen |
|--------|------|---------|-----------|
| 0–96 | 0.0–4.0s | `A_sam_hero` — Sam to camera, daylight (IMG_8113 @8.0s) | Chat card ghosted at 18% opacity. "hey SAMI" types on f8–f30, "can I go hard / today?" types on f34–f70, both hold to f96 |
| 96–180 | 4.0–7.5s | Same shot continues underneath | Chat card snaps to full opacity, holds wide 12 frames so the green bubble reads, then pushes in 0.95→1.36× onto "No — today should not be the hard day." and holds |
| 180–240 | 7.5–10.0s | `C_bunch_dawn` — group from behind (IMG_8112 @1.6s) | PR card 1 "Your fastest 10 miles in 2026!" fades in f196 |
| 240–288 | 10.0–12.0s | `D_bunch_fast` — riders alongside (IMG_8112 @13.1s) | PR card 1 holds; PR card 2 "CP 5 lap TT" fades in f238 |
| 288–348 | 12.0–14.5s | `B_sam_look` — Sam looks at camera (IMG_8113 @16.8s) | **OOPS** hero text from f296 |

Text system per `streeka-ride-reel/references/text-system.md`: hero is BarlowCondensed-Black
190pt uppercase `#F5EFE6`, left aligned, tracking −3, shadow y+8 blur 16 @0.85. Support is
AtkinsonHyperlegible-Bold 54pt mixed case, same colour, shadow y+4 blur 20 @0.75.
No auto-captions. Frames 180–296 carry no text but the PR cards.

## Hook alternatives

- **A (built): type the question over the ride.** Motion in the first second, and the viewer is
  reading Sam's own words before they know there's a punchline. Recommended.
- B: open on the SAMI screenshot cold, full frame, then pull out to the ride. Higher clarity,
  lower motion — the first frame is a wall of text, which is a weak thumbnail.
- C: open on `IMG_8111` — dark, lights on, group at the meet point — then the question. Sets the
  scene but spends 2s before anything happens. Too slow for 14s.
- D: open on the PR notification, then rewind. Gives away the ending; the joke is the order.

## Caption

**Option A — CHOSEN 2026-08-13. Plays the cut's order (ask → refused → did it anyway). Final:**

> Asked SAMI if I could go hard today. It said no.
>
> Wednesday was the week's quality slot, I'd missed it, and Thursday was meant to be the easy
> spin that protects Saturday. All very reasonable.
>
> Fastest 10 miles of 2026. PR on the 5 lap TT.
>
> Sorry SAMI.
>
> If you're going to go hard even when you're not supposed to, at least get a coach that tells
> you what it'll cost. Comment APP and I'll send you the link.

**Option B — rejected. Owned the chronology:**
> Rode hard Thursday morning. Asked SAMI about it afterwards, which is the wrong order and I
> know it. […] Saturday is going to be a problem.

CTA is comment-gated on the keyword **APP**, delivered by ManyChat (installed and confirmed by
Sam 2026-08-13).

### Measure this one on follows, not comments

`context.md` records the closest precedent on @structuredsam: a narrower AI-prompts reel took
~4,094 views and produced **~90 prompt comments but only four follows**. Comment gates reliably
produce comments on this account; they have not produced followers. This reel is the format that
*does* convert — real footage drove 18 of 19 tracked follows on @streeka.cc — so the gate is
being applied to the strongest content type, which is exactly why it is worth one clean test.

Per `state.md`, the API withdrew per-post follows in April 2026 and Instagram's in-app Content
view is the only remaining source. **Screenshot per-post follows for this post specifically.**
Do not read comment volume as success.

## Still open

- **Typing SFX** over "hey SAMI" — **done by Sam in Edits, 2026-08-13**, not in the Palmier
  timeline. Palmier reported `canGenerate: false` so `generate_audio` was unavailable. The
  Palmier project and the `v2` export therefore have no audio; the finished cut lives in Edits.
- **Music bed** — added in-app so Instagram keeps audio attribution. Instrumental, no vocal,
  roughly −20dB. The timeline currently carries **no audio at all** (proxies rendered `-an`), so
  there is nothing to duck against.
- **Publishing** — not done, requires explicit approval.

## Build record

Built 2026-08-13 in Palmier Pro via MCP.

- Proxies rendered with `streeka-ride-reel/scripts/make-proxy.sh` at 1080x1920, scale-only.
- Chat card is a crop of the screen recording at t=33s, `crop=1290:1285:0:275` — removes the
  status bar, the dynamic island and the keyboard, leaving question + answer as a floating card.
- Push-in built with `position` + `scale` keyframes, not a pre-rendered zoom.

**Two box-clipping failures hit on this build, both silent:**

1. "can I go hard today?" at 60pt in a `height: 0.085` box rendered as "can I go hard" — the
   wrap fell outside the box. Fixed by going to 54pt and an explicit `\n` with `height: 0.20`.
2. "OOPS" at 190pt in a `height: 0.16` box rendered **nothing at all** — no error, no partial
   glyph, an empty frame. Fixed at `height: 0.26`.

The rule that would have caught both: a one-line hero box needs ~`0.13 × (fontSize / 118)`, so
190pt needs ≥0.21. Two lines of support text at 54pt need ≥0.17. Always capture the frame.

Third gotcha, new: `typewriter` animates **per word** at `perWordFrames: 6`, not per character.
Size the animating clip to `words × 6` frames and follow it with a static clip for the hold.
It draws a blinking cursor while typing, which is what sells the beat.

v1 → v2: the second bunch shot was sourced from IMG_8112 @11.8s, which is inside the segment
where the camera tumbles — it exported as an unreadable close-up of a wheel. Retrimmed to
@13.1s. **The contact sheet at 0.15/0.5/0.85 sampling missed this**: the tumble sits between
sample points. On handheld/selfie-stick footage, sample the clip at 0.5s intervals before
trusting a segment.

## What to film next time

- Something at the meet point in daylight — 02 is the only "before" material and it is too dark
  to cut with the rest.
- A reaction shot. The joke lands on Sam's face in `B_sam_look` by luck, not by plan.
- The phone in the hand, in shot, on the bike. The chat card is composited over the ride because
  there is no footage of Sam actually reading it.
