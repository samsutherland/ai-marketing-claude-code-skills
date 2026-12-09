# Reel draft — "the app isn't good enough yet"

**Date:** 2026-08-28 (Friday) · **Account:** StructuredSam · **Series:** none — founder / build-in-public
**Status:** **draft — hook burned in, caption written, awaiting Sam's approval.** Per `../AGENTS.md`
a content approval is not a publish approval.

---

## Source

`~/Downloads/IMG_8283.MOV` — 3:03, 3840×2160 HEVC, rotation −90 (portrait), shot in the kitchen
after the morning ride. Talking to camera, no ride footage. Three other clips from today
(IMG_8280 ×3, 4–24s) are unrelated and unused.

**Audio came off Sam's external mic**, not the phone: the stream is dual-mono (L/R correlation
1.0000), where the phone's own clips from today are true stereo (0.04). The mic worked. Two
limitations in the capture, neither fatal:

- Band-limited to ~9.8 kHz — a compressed wireless link. Worth checking whether the mic paired
  as a Bluetooth headset rather than using its own transmitter, because that is the difference
  between this and its full bandwidth.
- Recorded quiet: −29.5 LUFS integrated against a platform norm nearer −14.

**Level was left as recorded, at Sam's call.** A mastered version was built (−16.3 LUFS,
limiter touching 0.06% of samples) and rejected — the original was preferred. A room-tone bed
to even out the cut seams was also built and rejected: Sam's read was that added ambience is
just noise over the speech, and he is right that the recording did not need it (SNR ≈ 26 dB).

**Known defect, left in:** a mic knock at 1:11.8, right on "it's going to be." Eleven samples
peak at −1.8 dBFS; the audible event is about 100 ms. A 100 ms duck fixes it without touching
anything else. Sam has not taken it up yet.

---

## The cut — 1:28.6, 1080×1920, 30 fps

Speech only. 36 cuts, every one of them silence; no words removed. Gaps tightened to ~0.18 s so
it stays tight without sounding breathless.

Trimmed off the end: the take's last line lands at 2:12, then 42 seconds of dead air (with
something loud around 2:27–2:38) and a stray "Cheers" at 2:55. All dropped. If Sam wants the
"Cheers" as a sign-off it can be spliced back on.

Whisper hid some real pauses inside stretched word timings, so cuts were also placed inside 18
long words using an energy floor. The finished cut re-transcribes at 97.5% against the original
— the differences are filler-word variance ("like", "and"), not missing audio.

Captions: burned in, one word at a time, **Space Grotesk Bold, pure white, no shadow, no
outline**, lower third at y 0.8, 72 px — the house caption recipe, explicitly *not* the
hand-placed OST style. "Streaker" corrected to "Streeka" throughout.

---

## The angle

Two things happen in this video and only one of them is the post.

The weaker one is the opening 8 seconds — a bloke told him he sees his face every time he opens
social media. It flatters the account and does nothing for a cyclist.

The real one is the turn at ~0:50: he nearly hired someone to do content, looked at the numbers,
and found the marketing was already working. What wasn't was the app itself. So he is spending
his time on the product instead of buying more reach.

That is a founder admitting his own product falls short, in public, and then saying what he'll do
about it. On an account whose best-performing opens all admit something, it is the strongest
material Sam has put on camera in a while — and it lands on the confidence philosophy without
reciting it: the app's job is to keep you moving forward, and he doesn't think it does that well
enough yet.

**Sam's call on the opening, 2026-08-28:** keep it. The first 8 seconds are a compliment paid
to Sam rather than anything a cyclist needs, and the hook has to work against them, but the
cut stands as approved. Not revisited.

---

## Hook — burned in

Two-tier OST, first 3.6 s, over a soft top scrim.

| Tier | Text | Spec |
|---|---|---|
| Hero | `I ALMOST` / `HIRED A` / `MARKETER` | Barlow Condensed Black, 118, `#F5EFE6`, uppercase, left at x 65, lines at y 170/262/354, tracking −3, shadow on |
| Support | `then i read the numbers.` | Atkinson Hyperlegible Bold, 42, `#F5EFE6`, lowercase, y 492 |

All three hero lines are 7–8 characters, inside the 10-character budget at 118. The support line
sets on one line at 42.

**Deviation from `streeka-ride-reel/references/text-system.md`, on purpose:** the OST system puts
hero text in the frame's negative space, which on ride footage is dark road or sky. This frame's
negative space is white kitchen cabinets, so off-white type is invisible over it. A dark gradient
scrim (0.60 alpha at the top edge, gone by 42% height, fades in and out with the text) restores
the off-white-on-dark relationship the system assumes. Without it the house spec cannot be used
in this room at all.

The hook and the caption's first line now carry the same admission, which is the right pairing —
the confession is that he nearly outsourced the problem, not that the product is bad.

### Hook alternatives

1. **`I ALMOST` / `HIRED A` / `MARKETER`** — **the one burned in.** Confession first, and it sets
   up the turn the video actually makes.
2. **`THE APP` / `ISN'T GOOD` / `ENOUGH YET`** — **rejected by Sam, 2026-08-28.** It was the
   first recommendation here and it was the wrong call. Sam: *"I'm not saying the app isn't good
   enough in big bold letters."* He says a softer version of it on camera; a hero card states it
   flatly to 2,660 people, which is a different claim with a different half-life. **Do not
   re-propose product-deficiency lines as hero text on this account.**
3. **`MY ADS WORK.` / `MY APP` / `DOESN'T.`** — same problem as 2, and "MY ADS WORK." is 12
   characters against a 10-character budget at 118.
4. **`YOU DON'T` / `HAVE TIME` / `TO TRAIN` / `LIKE A PRO`** — leads with the viewer's own life
   instead of Sam's. Best hook for a cyclist, but four lines is over the two-to-three-word rule
   and it doesn't match what the audio says for the first 40 seconds.

---

## Caption

> I nearly hired someone to do my content last week.
>
> Then I looked at the numbers. People are finding us — the posts are doing their job. It's what
> happens after you download it that isn't good enough yet.
>
> So I'm not hiring a marketer. I'm spending the next stretch fixing the app.
>
> Two blokes said something to me on the ride this morning. One of them sees my face every time
> he opens Instagram. The other played my own pitch back at me: there are loads of apps that'll
> tell you what to do — the point of this one is that it keeps you moving forward.
>
> That's the part I want to get right. Most of us aren't training like professionals. We've got
> jobs and kids and weeks that come apart. You still need to know you're moving forward.
>
> Back to work.

**Notes:** the first line is all that shows before "more" and it has to be the confession — it
also matches the burned-in hook, so the two don't fight. No link and no comment gate; `state.md`
records that gates on this account buy comments and almost no follows, and this post's job is
credibility. Streeka is named in the video, so the series rule about keeping the name out of the
copy does not apply here.

**Shorter alt:**

> I nearly hired someone to do my content last week. Then I looked at the numbers — the posts are
> working fine. It's what happens after you download the app that isn't good enough yet.
>
> So I'm not hiring a marketer. I'm fixing the app.
>
> Most of us aren't training like professionals. We've got jobs and kids and weeks that come
> apart. You still need to know you're moving forward. That's the part I want to get right.

**Hashtags:** #cyclingtraining #buildinpublic #sydneycycling #trainingapp #cyclingcoach
#aicoaching #indiehacker #streeka

---

## Music

None, and it should stay that way. The value here is that it sounds like Sam thinking rather than
like content, and a bed would compete with a voice that is already quiet.

## What to film next time

- **Check the mic's connection mode before recording.** ~9.8 kHz means it went through a
  compressed link. One check at the start of the take is the whole fix.
- **Watch the bench.** The knock at 1:11.8 is the only unrecoverable defect in three minutes.
- **Start on the point.** The first 8 seconds are a compliment paid to Sam. The reel really starts
  at "the other one said…" — worth opening there next time and letting the compliment go.

## Build record — 2026-08-28

**Exports (in `~/Downloads/`):**

| File | What it is |
|---|---|
| `reel-fixing-the-app-2026-08-28.mp4` | **the deliverable** — cut + captions + `I ALMOST / HIRED A / MARKETER` hook, 88.6 s |
| `reel-messaging-working-2026-08-28.mp4` | cut + captions, no hook. The approved base. |
| `reel-messaging-working-2026-08-28-v2.mp4` | rejected — room-tone bed |
| `reel-messaging-working-2026-08-28-v3.mp4` | rejected — mastered to −16.3 LUFS |

v2 and v3 are superseded and can be deleted.

**Built with ffmpeg + mlx-whisper (large-v3-turbo), not Palmier** — the job was a speech-gap cut
and a caption track over a single clip, which is a script rather than a timeline. Working files,
including the cut plan and the two `.ass` tracks, are in this session's scratchpad and are not
preserved. If this needs re-cutting after the scratchpad is gone, it rebuilds from the source in
about ten minutes.
