---
name: streeka-ride-reel
description: Turn a ride or gym session into a finished vertical Reel for StructuredSam. Two lanes — cut picture to Sam's voiceover, or, when there is no VO, carry the story on the two-tier on-screen text system alone. Applies the text system, denoises any VO, exports 1080x1920. Use when Sam has footage, mentions a ride reel, ride notes, a race debrief, says he isn't sure what to say about a ride, or asks to cut/edit footage into a Reel.
---

# Streeka Ride Reel

Sam films on the bike. Sometimes he talks about it afterwards and sometimes he doesn't.
This turns either one into a Reel.

Read `references/text-system.md` completely before writing any on-screen text. Read
`../marketing-os/context.md` for voice and accuracy constraints. If the reel belongs to a
running series, read the previous episode's caption before writing this one's.

## The rule that shapes everything

**Words first, picture second.** Never cut first. Cut the footage first and you write to fit shots
you happen to have, which produces a montage. Decide what the reel says, then cut picture
underneath it, and you get a story.

There are two ways to deliver those words, and picking the wrong one wastes a day.

### Lane A — voice-led (the default)

Use it when Sam has something to say and is willing to say it. The strongest reels on this
account are here.

1. Sam dumps a spoken debrief
2. You transcribe it and write the script
3. Sam records the voiceover against that script
4. You cut picture to the voice
5. Text, audio cleanup, export

Steps 1–3 are Sam. Steps 4–5 are you. Step 2 decides whether the reel is any good.

### Lane B — text-led, no VO

**Use it when Sam has filmed and nothing else.** The trigger is him saying some version of *"I'm
not sure what to say about it really"*, or handing over footage with a written note instead of a
recording. Do not stall waiting for a voiceover he has not offered to record — deliver Lane B and
say the VO script is there if he wants to upgrade it.

1. Sam dumps footage and a written or spoken note about the week
2. You survey the footage and find the argument buried in the note
3. You cut picture to that argument and hang the two-tier text on it
4. Export silent; Sam adds music in-app

**Sam's input is filming. Everything after that is yours.** He said it plainly on the EZ McCarrs
build: *"that's not bad for me doing practically zero but film. This could be the workflow."*
Treat Lane B as the standing default for a plain ride day, and reserve Lane A for reels where his
voice is genuinely the content — a race debrief, a result, an argument he wants to make himself.

**What Lane B needs from the footage that Lane A does not:** a person on screen. Text over B-roll
with nobody in it reads as a stock montage. EZ McCarrs worked because Sam was on screen twice.

**Sam is the strongly preferred person, but other riders will carry a reel.** Amended 2026-08-25 on
the Mossy Hills build, where he filmed no shot of himself at all and the reel still held up on two
mates in daylight. Ask for a shot of him — it is the cheapest thing he can do and it is what makes
this a founder account rather than an account about a bunch — but **do not stall a build over it
when other riders are in the footage.** Push for Lane A or a reshoot only when there is no face in
the shoot at all.

Two Lane B reels in a row with no Sam in either is the line. Read the previous episode before
deciding; if he was absent from that one too, say so and ask for a shot before cutting.

**What Lane B must not become:** a montage with captions. The note still has to contain a real
idea, and finding it is still the step that decides whether the reel is any good. On EZ McCarrs
the note said "I skipped the hard ride and did an easy one instead"; the idea underneath it was
*the only option he'd booked was the hard one, so the alternative was nothing.* That is the reel.
If you cannot find an idea like that in the note, ask Sam a question rather than cutting.

## Inputs

- **Footage folder** — usually on the Desktop
- **Spoken debrief** — pasted as text, or an audio file to transcribe
- **The VO** — Lane A only. Sam records it after approving the script. Usually the newest file in
  `~/Downloads`; the name is meaningless (`My Song 9.wav` was a voiceover)
- **Stills** — often arrive separately and later, as `.HEIC` in `~/Downloads`. Ask for them: they
  cover the beat the video always misses (see "Stills" under Step 4)

On Lane A, if the VO is not there yet, stop after the script and ask for it. Do not cut to a voice
that does not exist. **On Lane B there is nothing to wait for — build the reel.**

---

## Step 1 — Survey the footage

```bash
streeka-ride-reel/scripts/inspect-footage.sh "/Users/samsutherland/Desktop/FOLDER" /tmp/scratch
```

Then **read the contact sheets it writes**. Do not plan a cut from filenames and durations.

Produce a clip inventory: what is in each clip, which beat it serves, and which clips are
unusable. Expect a third of the footage to be pointing at the road surface.

Two things to look for that are easy to miss:

- **The long clip is often the story.** Eleven unbroken minutes of empty road after getting
  dropped is not boring footage, it is the emotional payload. Sam never films the moment it goes
  wrong — nobody does — but the consequence is usually there at length.
- **The orientation column.** See the failure modes at the bottom. Check it every time.

## Step 2 — Write the script

Write a dated draft into `.streeka/draft-reel-<slug>-<YYYY-MM-DD>.md` containing:

- **Facts as supplied** — bulleted, from the debrief, nothing added
- **Accuracy flags** — every number, name, date and claim you could not verify, stated as a
  question Sam has to answer. Dates on footage that disagree with a posting date go here.
- **The clip inventory** from step 1
- **A cut table**: time | VO | picture, with clip references
- **Hook alternatives** — three or four, with a recommendation and the reason
- **Caption** — matching the series' existing shape if there is one
- **What to film next time** — the gaps this shoot had

Voice rules: start in the action, concrete detail, dry, no motivational arc. State the failure
plainly and early, then turn on the one thing that actually improved. Trim the thinking-out-loud
from the debrief ("I don't know if", "what else", the footage apology) — that is speech, not
story.

Never invent a number. If the VO wants "twenty minutes alone" and the debrief did not say it,
flag it instead.

**Lane A: stop here and get Sam's sign-off on the script before he records.**

**Lane B: do not stop.** There is no recording to gate, and the draft is the record, not a
permission slip. Build the cut, deliver it with the caption, and put the open questions in the
Accuracy flags section for him to answer against a finished reel. He answers them faster looking
at the thing than reading about it.

## Step 3 — Locate and read the VO *(Lane A only — Lane B skips to Step 4)*

```bash
ls -t ~/Downloads | head -5
ffmpeg -nostdin -i "VO.wav" -af "silencedetect=noise=-38dB:d=0.4" -f null /dev/null 2>&1 \
  | grep -E "silence_start|silence_end"
```

If the audio was recorded **while riding**, the silence map below will come back empty and the
transcript will not be trustworthy — go to "Noisy audio" before cutting anything.

The silence map gives you phrase boundaries before you import anything. Long gaps between
phrases are a gift — Sam often leaves a real pause where the script asked for one, and the cut
should be built around it rather than imposing it.

If unsure whether a file is speech or music, render a waveform: speech shows discrete syllable
bursts with gaps, music has a steady envelope.

```bash
ffmpeg -nostdin -i "VO.wav" -filter_complex "[0:a]aformat=channel_layouts=mono,showwavespic=s=1400x300:colors=white" -frames:v 1 wave.png -y
```

## Step 4 — Build the cut

**Proxies, not originals.** Render only the segments you need, already reframed:

```bash
streeka-ride-reel/scripts/make-proxy.sh IN.mp4 /tmp/scratch/proxies/C_bunch.mp4 67.0 8.0
```

Name them by beat (`A_sam_tocam`, `G_empty_road`) so the timeline reads. Give each a second or
two of handle either side.

**Stills.** Sam's photos cover the beat the video always misses — the coffee stop, the finish, the
thing he stopped to look at. Two things about them:

- **They decode portrait and probe landscape.** `ffprobe` reports an iPhone still as 4032×3024;
  ffmpeg autorotates on EXIF and decodes it 3024×4032. Crop off the probed numbers and you get a
  sideways frame. Same failure as the rotation gotcha on video — check the decode, not the probe.
- **Give a still a hint of movement.** Cutting from moving footage to a frozen frame reads as a
  glitch. Build it as a short proxy with a slow push-in — pre-scale the crop to 2160×3840 first,
  which kills the jitter `zoompan` gives on a 4K source, then `zoompan` 1.0→1.045 over the clip:

```bash
ffmpeg -v error -i still.jpg \
  -vf "crop=2268:4032:378:0,scale=2160:3840,zoompan=z='min(zoom+0.00079,1.045)':\
x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=58:s=1080x1920:fps=24,setsar=1" \
  -frames:v 58 -c:v libx264 -preset veryfast -crf 20 -r 24 -an out.mp4
```

Then in Palmier:

```
manage_project  action=create, name=..., aspectRatio=9:16, fps=24, quality=1080p
import_media    source={path: "/tmp/scratch/proxies"}   # directory import, one call
add_clips       the VO at startFrame 0
get_transcript  granularity=segments                     # exact word timings, in frames
```

`add_clips` **rejects `trackIndex: 0` on an empty project** — "track index 0 out of range
(0..-1)". There is no V1 until something creates it. Omit `trackIndex` on the first call and let
it auto-create; only then are indices addressable.

**On Lane B, place picture with `startFrame` + `endFrame`, not `source`.** With no voice to sync
to, cut each proxy to its exact length and drop it in frame-exact. That sidesteps the `source:
[a, b]` truncation gotcha entirely and gives contiguous picture with no black gaps. Verify with
`blackdetect` on the export rather than trusting it.

**Inserting a beat into a finished cut: move the last clip first.** `move_clips` resolves
destination overlap the way `add_clips` does — it trims or removes whatever is already there.
Shifting clips in timeline order clobbers them; shifting from the end backwards leaves a clean gap
to drop the new clip into. Text clips on other tracks then move by id in one batched call.

Trim the VO's leading silence by re-adding it with `source: [firstWordSeconds - 0.4, end]`, so
speech starts around frame 10. Re-read the transcript afterwards — every subsequent frame number
comes from it.

Now place picture against those frame numbers. Cut **on** the line, not near it: a shot that
changes exactly as a sentence starts reads as intentional. Where the VO has a gap, let one shot
run through it.

Check the transcript against the script. Local ASR mishears — "sat in for the whole lap" came
back as "signed for the whole app", "one and a half" as "one. 5 5." You are reading it for
accuracy, not just timing.

## Step 5 — Text

Follow `references/text-system.md` exactly. In summary: hero tier of two or three words in
BarlowCondensed-Black, support tier in lowercase AtkinsonHyperlegible-Bold, `#F5EFE6`, left
aligned, on **separate tracks**, with long stretches carrying nothing.

Do not use `add_captions`. Auto-captioning every word produces flicker-length orphans and reads
as generated even when the styling is right. This account's text is designed, not transcribed.
If Sam explicitly asks for word-by-word captions, author them with `add_texts` — see "Noisy audio".

Where the picture is doing the work — a held silence, a landscape, the payoff shot — put nothing
on screen at all. That restraint is most of the style.

Verify with `capture_frame` on every text clip. Read the frames.

## Step 6 — Audio

**Lane B has no audio step.** Cut the proxies with `-an` (`make-proxy.sh` already does) and export
silent. The source audio is wind and road, there is no voice under it to protect, and Sam's music
goes on in-app anyway. Confirm the export carries one stream, video.

Lane A:

```
denoise_audio  clipIds=[voClipId], strength=0.7
```

Then measure it, do not assume:

```bash
ffmpeg -nostdin -ss <quiet> -t 5 -i out.mp4 -af volumedetect -f null /dev/null 2>&1 | grep mean_volume
ffmpeg -nostdin -ss <speech> -t 4 -i out.mp4 -af volumedetect -f null /dev/null 2>&1 | grep mean_volume
```

A good result drops the noise floor by 8–10 dB while leaving speech within about 1 dB. If speech
drops much more than that, lower the strength — it is over-gating.

Sam's preferred cleanup is Adobe Podcast. If the built-in denoise is not good enough, say so and
offer to swap in a cleaned WAV; the cut is locked to word timings that will not move.

## Step 7 — Export and check

```
export_project  mode=video, codec=H.264, resolution="Match Timeline",
                outputPath=~/Desktop/<slug>-v1.mp4
```

Sample 8–10 frames across the export and read them. Confirm: no clipped text, no text over the
silence, cuts landing on lines, nothing on its side.

## Step 8 — Hand back

Report the export path, the beat table as built, what you measured, and what is left. Normally
left for Sam:

- **The music bed** — added in-app so Instagram's audio attribution is kept. Instrumental, no
  vocal, no build, roughly −20 dB under the VO, and it must drop out entirely across any
  designed silence. **On Lane B the whole reel is silence, so the bed simply plays through** —
  tell Sam not to duck it under the text-free beats, which are visual pauses, not audio ones.
- **Publishing.** Never publish or schedule. `../AGENTS.md` requires explicit approval
  immediately before any public action, and a script approval is not a publish approval.

Update the draft file with a build record: what was built, the frame table, and anything learned
about the footage or the tooling.

## Noisy audio — talking to camera while riding

Filming while riding puts a loud, *varying* wind and road floor under the voice. Two tools you
would normally reach for both fail on it. Observed on IMG_8149 (2026-08-20).

**Palmier's ASR invents sentences from road noise.** `get_transcript` and `add_captions` produced
"Yeah, so I'm just gonna go and get some breakfast" out of ~1.5s of pure noise — twice, at two
different cut points — and mistimed real words by ~0.5s, which is enough to make you trim into a
word. Never trim a boundary on Palmier's word timings alone on this kind of audio.

Transcribe separately instead:

```bash
uv tool install --python cpython-3.12.13-macos-aarch64-none mlx-whisper   # see arch note below
mlx_whisper --model mlx-community/whisper-large-v3-turbo --language en \
  --word-timestamps True --output-format json --output-dir /tmp/scratch audio.wav
```

`uv` picks the x86_64 framework Python by default and mlx then fails to load with an
"incompatible architecture" dlopen error — pin an aarch64 interpreter as above.

**Whisper stretches word end-times across silence.** A word before a two-second pause is reported
as two seconds long, so whisper's inter-word gaps are *not* pauses and will not find dead air.
Use whisper for word identity and order only; get silence from the envelope.

**`silencedetect` returns zero silences** — the noise floor sits above any threshold you would
pick, even −50dB. A fixed gate on the voice band fails too, because road noise swings ~10dB and
a loud stretch scores as speech. What works is a **locally adaptive** floor:

```
band-pass 300–3400Hz  →  RMS at 20ms  →  threshold = 20th percentile over ±4s, +7dB
```

Validate the mask against a span you know is speech and one you know is noise before trusting it.
On IMG_8149 that separated 92% / 5%, and correctly rejected a loud-road stretch a fixed gate
had scored as speech.

**Then measure the result, do not eyeball it.** Count silence runs over 0.5s in the export:
the IMG_8149 recut went from 21 runs / 19.4s / 2.3s longest, to 2 runs / 1.3s / 0.7s longest.

**If captions are wanted on this footage**, author them yourself with `add_texts` from the whisper
word timings — map each word through its clip's `trimStartFrame` to a timeline frame — rather than
letting `add_captions` transcribe. You get correct text, correct timing, and no phantom lines.
(The designed two-tier text system in Step 5 is still the default for this account; see the note
there. Sam asked for word-by-word captions on IMG_8149 specifically.)

---

---

## Failure modes, all observed

**Rotation metadata.** Action and 360 cameras write `rotation=-90` on some clips and not others.
ffmpeg applies it on decode, so a clip that probes as 3840x2160 may decode as 2160x3840 portrait.
Cropping "to 9:16" without checking fights the rotation and fills three shots with sky. On the
WHRR shoot, 12 of 13 clips were rotated and one was not. Check per clip; the scripts do.

**Box clipping.** Changing a text clip's `content` re-runs auto-fit and silently discards pinned
`transform` geometry. Symptom: a missing last word or second line, no error. Re-apply the
transform after every content change and verify by capturing the frame.

**Height 0.08 fits one line.** Two lines of 42pt support text need 0.13. Two lines of hero need
0.26, three need 0.42.

**`width: 0.86` gives ~750px, not 929.** Longer lines wrap, the extra line falls outside the
height you set for the line count you wrote, and it is clipped with no error. Budget 10
characters per hero line at 118pt. See the table in `references/text-system.md`.

**`add_clips` with `source: [a, b]` truncates the frame count**, leaving one-frame black gaps
between adjacent clips. Ask for `(frames + 0.5) / 24` seconds.

**Sam may recut the VO himself and swap it into the timeline.** Re-read `get_transcript` and
rebuild picture and text against the new frames — do not assume the old cut still lines up. Then
**measure the noise floor before denoising**: his own cleanup already lands around −84 dB, and
`denoise_audio` on top of that only risks gating speech.

**ASR errors in the transcript.** Always read it against the script before it becomes captions.

**Filling silence.** The instinct is to cover a gap with text or music. On this account the gap
is usually the point. Leave it.

**Paths with spaces.** `for f in $(ls ...)` word-splits `Palmier Pro` and `WHRR 2`. Use `while
IFS= read -r` or explicit filenames.

## Worked examples

**Lane A** — `.streeka/draft-reel-whrr-ep2-2026-08-10.md`: a 33.7s reel from 15 GB of 4K POV
footage and a 40s voiceover, including the extracted text system and the full frame table.

**Lane B** — `.streeka/draft-reel-easy-mccarrs-2026-08-23.md`: a 26.6s reel from six clips, three
photos and a written note, with no voiceover at all. Read it for the shape of a text-led build —
the clip inventory, how the idea was pulled out of the note, the frame table, and the measured
checks. Its build record carries the `add_texts` findings that are now in
`references/text-system.md`.
