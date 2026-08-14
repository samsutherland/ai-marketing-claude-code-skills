# Draft Reel — West Head Road Race, Episode 2

**Date:** 2026-08-10
**Account:** StructuredSam (personal, founder VO over own POV footage)
**Pillar/slot:** Weekend — Ride Notes / Proof
**Series:** West Head Road Race, episode 2 of an ongoing series
**Source:** Sam's spoken debrief 2026-08-10; footage `/Users/samsutherland/Desktop/WHRR 2`
**Status:** DRAFT — not approved for publishing

---

## Episode 1, for continuity

Posted 2026-04-01, 45 likes, 7 comments. Caption in full:

> West Head Road Race.
>
> First C grade start.
>
> Got dropped on the third climb. 25k alone to the finish.
>
> But I held the front bunch through the split at 16k — and six months ago I doubt that was possible.

**The series template, which episode 2 should keep:** name the race, state the context, state
the failure plainly and early, then turn on the one thing that actually improved. No triumph.
No lesson. The turn does the work.

---

## Facts as supplied

- Second time at West Head Road Race
- Held the bunch for the **entire first lap**
- Got to **the wall**, about halfway through the second lap, and came off the back
- **Could not get back on**
- Stated target beforehand: **stay with the bunch for the whole first lap**
- So: target exceeded, then dropped

### Accuracy flags — resolve before recording

1. **The footage is dated 2026-03-22. Episode 1 posted 2026-04-01.** That puts this race
   *before* episode 1 went up. Either episode 1 covers an earlier round and was posted late,
   or this folder is not the second race. **Confirm which race this is before any "second
   time" or "last time" line goes in.** The whole script leans on it.
2. **Five months have passed.** Do not write it as this weekend. Either say when it was or
   keep it tenseless. Episode 1's caption is already tenseless, which makes this easy.
3. **"The wall"** — written here as a named feature of the West Head course. If it is not the
   local name, say what it actually was.
4. **How long alone?** The VO wants a number for the solo section. Clip 11 is 11 minutes of
   continuous footage but that is not the same as time alone. Get it from the file. Do not
   estimate.
5. **Episode 1 says "dropped on the third climb," this says "the wall."** If they are the same
   feature, use one name across both episodes. A series that renames its own landmarks reads
   as invented.

---

## What the footage actually contains

13 clips, 4K, 24 fps, landscape, ~26 minutes total. Bar-mounted 360 camera — hands on the
hoods and the head unit are in almost every frame, which is good: it reads as real.

| # | File | Dur | Content | Use |
|---|---|---:|---|---|
| 01 | `..._110` | 21s | **Sam to camera**, dawn, Rapha cap, sun through trees. Rotated 90°. | **Opening.** The only face in the whole shoot. |
| 02 | `..._111` | 25s | Start area: riders, event flags, race numbers, then rollout past a cone | Context beat |
| 03 | `..._112` | 64s | In the bunch, clean POV, wheels ahead | Lap 1 |
| 04 | `..._113` | 39s | Tight behind wheels, Attaquer kit | Lap 1, closest-quarters shot |
| 05 | `..._114` | 255s | First ~60s riders ahead; **after that the camera points at the road** | Salvage the first minute only |
| 06 | `..._115` | 47s | Bunch, green jersey ahead | Lap 1 |
| 07 | `..._116` | 144s | Bunch through corners, CPCC kit | Lap 1, best movement |
| 08 | `..._117` | 21s | Road thinning out, one rider ahead | The transition |
| 09 | `..._118` | 9s | Dark, then two or three riders ahead | The transition |
| 10 | `..._119` | 152s | Mostly empty road, occasional rider | Coming off |
| 11 | `..._120` | **676s** | **Eleven unbroken minutes of empty road.** No bunch, no wheel to follow. | **The payload.** See below. |
| 12 | `..._121` | 17s | Finish area: riders at tables, RCC and Sydney CC kit, shop | The close |
| 13 | `..._122` | 73s | Loading the bike into the car boot | Optional final beat |

**Clip 11 is the reel.** You have eleven straight minutes of nobody in front of you. You did
not film the moment you got dropped — nobody ever does — but you filmed the consequence at
length, and it is far more eloquent than the drop itself would have been. Cut to it hard, on
the word, and let it run longer than feels comfortable. The empty road *is* the story.

---

## THE TEXT SYSTEM — extracted from the 2026-08-08 project, 2026-08-10

Read out of `~/Documents/Palmier Pro/Untitled Project.palmier/project.json`, the advanced-bunch
reel. **This is the canonical StructuredSam on-screen text system.** It is two tiers, hand
placed. It is not a caption track.

### Tier 1 — hero

| Property | Value |
|---|---|
| Font | `BarlowCondensed-Black` |
| Size | 115–125 |
| Case | uppercase |
| Colour | `#F5EFE6` — warm off-white, **never pure white** |
| Alignment | left |
| Tracking | −3 |
| Line spacing | −25 |
| Outline | disabled |
| Shadow | black, y+8, blur 16, opacity 0.85 |
| Box | width 0.86, height 0.26 for two lines |

Two or three words. A statement, not a sentence.

### Tier 2 — support

| Property | Value |
|---|---|
| Font | `AtkinsonHyperlegible-Bold` |
| Size | 42 |
| Case | **lowercase** |
| Colour | `#F5EFE6` |
| Alignment | left |
| Shadow | black, y+4, blur 20, opacity 0.6 |
| Box | width 0.86, height **0.13 minimum** |

Carries the detail the hero line drops. Sits below the hero, around centreY 0.30.

### What made the first attempt look cheap

Roboto Condensed instead of Barlow; pure `#FFFFFF` instead of `#F5EFE6`; centred instead of
left; zero tracking instead of −3; a hard zero-blur shadow instead of blur 16; 92pt instead of
115–125. Any one of those is survivable. Together they read as auto-generated.

### The box-clipping gotcha, precisely

Setting `transform` geometry pins the text box. **Any later content edit re-runs auto-fit and
silently discards that geometry**, re-centring and resizing the box. Symptoms are a missing
last word or a missing second line, with no error.

- Always re-apply `transform` in, or immediately after, any call that changes `content`.
- `height: 0.08` fits exactly one line at 42pt. Two lines need **0.13**. Hero needs 0.26 for
  two lines, 0.42 for three.
- Check every text clip by capturing its frame. The clip that clips is never the one you expect.

---

## BUILD RECORD — cut assembled 2026-08-10

**Export:** `/Users/samsutherland/Desktop/WHRR2-ep2-draft-v1.mp4` — 1080×1920, 24 fps, 33.7s.
**Project:** `~/Documents/Palmier Pro/WHRR 2.palmier`
**VO:** `~/Downloads/My Song 9.wav`, head trimmed 3.92s.

Accuracy flag 1 resolved by Sam: episode 1 covers an earlier round and was posted late. The
"second time" framing stands.

### As built

| Frames | Time | Picture | VO |
|---|---|---|---|
| 0–130 | 0.0–5.4 | Sam to camera, dawn (clip 01, rotated CW) | "The target was to hold the bunch for one full lap." |
| 130–258 | 5.4–10.8 | Start area (clip 02) | "West Head, second time here. Last time I came off on the third climb." |
| 258–326 | 10.8–13.6 | Bunch through corners (clip 07) | "This time I sat in for the whole lap." |
| 326–380 | 13.6–15.8 | Close on a wheel (clip 04) | "Never went to the front, didn't need to." |
| 380–450 | 15.8–18.8 | Road thinning (clip 08) | — |
| 450–578 | 18.8–24.1 | Coming off the back (clip 10) | "Halfway around the second lap we hit the wall and I came off the back, and then I could not get back on." |
| **578–724** | **24.1–30.2** | **Empty road (clip 11). No caption, no card.** | **silence** |
| 724–806 | 30.2–33.6 | Cafe (clip 12) | "The target was one lap. I got one and a half." |

The VO gap fell at frames 578–724 — 6.1 seconds — which is within a few frames of the silence
this script asked for. The cut is built around it rather than imposing it.

### Technical findings worth keeping

- **12 of the 13 clips carry `rotation=-90` metadata** and decode as 2160×3840 portrait. Only
  clip 01 is true landscape and needs `transpose=1`. Cropping "to 9:16" without checking this
  fights the rotation and fills the frame with sky. Check rotation per clip, always.
- Captions: `RobotoCondensed-Black`, 92pt, uppercase, white, no outline, hard shadow
  (y+8, 75%, zero blur), centred at 0.2 height — the words sit in the sky, matching the
  reference set in `.streeka/example OST/`.
- Auto-captioning produced 43 clips including eleven 3–5 frame orphans ("the", "was", "get")
  that flicker. Merged down to 19 phrase clips, shortest 13 frames. **Any auto-caption pass
  needs this merge step.**
- Local ASR misheard two lines: "sat in for the whole lap" → "signed for the whole app", and
  "one and a half" → "one. 5 5". Both corrected by hand. Always read the transcript back
  against the script.

### Not done — needs Sam

- **Music bed.** Add in-app from Instagram's audio library so attribution is kept. Must drop
  out entirely across 24.1–30.2 and return under the last line.
- **Optional stat cards** (`WEST HEAD RD RACE`, `LAP 1 — HELD`, `LAP 2 — GONE`) were left out;
  the captions already carry it and the cards risked clutter. Easy to add if wanted.
- Confirm "the wall" is the course's name for that climb.

---

## Recommended cut (~34s)

| Time | VO | Picture |
|---|---|---|
| 0:00–0:05 | "The target was to hold the bunch for one full lap." | **Clip 01** — you to camera, dawn. Rotate 90°. Cold open, no music yet. |
| 0:05–0:11 | "West Head. Second time here. Last time I came off on the third climb." | **Clip 02** — start area, flags and numbers |
| 0:11–0:19 | "This time I sat in for the whole lap. Never went to the front. Didn't need to." | **Clip 07** then **Clip 04** — bunch through corners, then close on a wheel |
| 0:19–0:25 | "Halfway round the second lap we hit the wall, and I came off the back. Couldn't get back on." | **Clip 08** into **Clip 10** — road thinning, then one rider, then nobody |
| 0:25–0:31 | *(silence — let it run)* | **Clip 11.** Empty road. Hold it. No cut, no text, nothing. |
| 0:31–0:34 | "Target was one lap. I got one and a half." | **Clip 12** — the cafe, or hard cut to black |

**Word count:** ~70 words plus a six-second silence. The silence is the joke and the point;
do not fill it. If your delivery runs long, cut the "Never went to the front" line — the
picture already says it.

**Trims from the debrief:** drop "um, what, my hope, um, my target, let's say" and "so I
exceeded my target and managed to stay on all the way up to the wall on the second lap." That
last one restates the ending you have already delivered. Say it once.

---

## Hook alternatives

Test against the 0:00 line above.

1. "The target was to hold the bunch for one full lap." *(recommended — sets the bar before the result, so the ending lands either way)*
2. "I got dropped again. Further up the road this time."
3. "Last time I lasted three climbs. This time I got a lap and a half."
4. "I beat my target for this race and still got dropped."

Option 4 is the most Streeka of the four and the most likely to divide people, which is
usually a good sign. Option 1 is the safest structure.

---

## On-screen text

**Layer 1 — burned-in captions.** Word-by-word, standard StructuredSam style, lower third,
above the IG caption bar. Every VO word. **Nothing on screen during the 0:25–0:31 silence** —
not the captions, not a card. Empty road, empty frame.

**Layer 2 — three cards only.** Upper third, white, hard cut in and out, no animation.

| Time | Card | Note |
|---|---|---|
| 0:00–0:05 | *(none)* | The hook owns the frame |
| 0:07 | **WEST HEAD RD RACE** | Over the start-area shot |
| 0:13 | **LAP 1 — HELD** | Plain |
| 0:21 | **LAP 2 — GONE** | Same treatment as the card above. The rhyme is the point. |

**Do not put on screen:** the Streeka name or logo, a trial link, "link in bio", or a finish
position. This is the founder account and the series has never carried a CTA.

---

## Caption

Keeping episode 1's shape exactly.

> West Head Road Race, round two.
>
> The target was one full lap with the bunch.
>
> Got that, then came off at the wall halfway through the second. Couldn't get back on.
>
> One lap further than last time. That's the only number I care about today.

Confirm the round number and the timing before this goes anywhere. See accuracy flag 1.

---

## Music

Bed only, and **it must drop out entirely for the 0:25–0:31 silence**, then come back under
the last line. Instrumental, no vocal, no build. Pick from Instagram's own audio library so
the attribution stays. Mixed around −20 dB under the VO.

---

## Technical notes for the cut

- **Clip 01 is rotated 90°.** Rotating it for a 9:16 frame actually helps — it fills vertical.
- **Everything is 3840×2160 landscape** and needs reframing to 1080×1920. The action sits
  centre-low in almost every shot (bars, head unit, wheel ahead), so a centre crop biased
  slightly low works for the whole shoot. Reframe once, apply to all.
- **Clip 05 after ~60s is unusable** — camera pointed at the road surface. Skip it.
- **Original audio is wind.** Kill it entirely; this is a VO reel.
- 24 fps throughout, so no conform needed.

---

## What to film next time

Two gaps worth closing, both cheap:

1. **Nothing after the race.** Clips 12 and 13 are the cafe and the car boot with no
   commentary. Thirty seconds to camera in the car park, while it still stings, would be the
   strongest footage of the day and you would not need a scripted VO at all.
2. **No head unit close-up.** You have a Garmin in frame for 26 minutes and never once a
   readable shot of it. One three-second hold on the screen after the drop — speed, heart
   rate, whatever it said — would be a free stat card.
