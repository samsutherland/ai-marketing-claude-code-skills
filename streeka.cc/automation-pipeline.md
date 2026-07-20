# @streeka.cc — Pipeline reality + open work

> This documents the **actual** engine (in `~/git/ClaudeCode/ContentGenerator`) and the two things left to do:
> **activate** the streeka_cc account, and **add GPT Image 2** generated visuals. It is not a second strategy —
> strategy lives in the streeka_cc `references/` (see [README.md](README.md)).

## How the real engine works today

ContentGenerator already does end-to-end generate→publish. A reel is **a Hook (on-screen text) + a Caption**
laid over a video — not a talking-to-camera script.

```
trial-reel / conversion-reel        →  /tmp/new_reels.<account>.json   →  run_pipeline.py
(read references_dir: master plan,     (the handoff contract +             1. overlay hook text on a RANDOM
 hook-library, caption-templates,       copy-sense-check stamp)               source clip (assets.video_folder)
 conversion-reel-guide; analyze.py                                          2. add random music track
 reads reels.db top performers)                                            3. upload to GCS
                                                                            4. publish to IG (trial or --no-trial)
                                                                            5. log to reels.db (the feedback loop)
                                                                            6. cleanup + summary
```

- **growth mode** = trial reels (non-followers, goal = follows). **conversion mode** = regular reels
  (`--no-trial`, warm followers, goal = Streeka signups).
- The `reels.db` + `analyze.py` loop is the learning system; `recycle.py` re-queues proven performers.
- `last30days` (this repo) is the natural upstream research feed for new "Train Smarter" / "The Feed" angles.

## Gap 1 — streeka_cc isn't activated

The references exist, but `config.json` only has `structuredsam` and `dearlouise` as live accounts —
**streeka_cc has no config block**, so it can't publish. To activate, add to `ContentGenerator/.config/config.json`:

```jsonc
"streeka_cc": {
  "instagram": { "access_token": "<streeka.cc long-lived token>", "ig_user_id": "<streeka.cc IG business id>" },
  "db_path": "~/.structuredsam/accounts/streeka_cc/reels.db",
  "assets": { "video_folder": "<streeka.cc clip folder>", "music_folder": "<music>", "font_path": "..." },
  "references_dir": ".config/accounts/streeka_cc/references",   // already exists
  "gcs": { "bucket_name": "streeka-cc-reels", "credentials_path": "~/.gcp/instagram-poster-key.json" }
}
```

**Needed from you:** the streeka.cc IG business account token + user id, a GCS bucket, and a source clip/music
folder (or we let GPT Image 2 below replace the stock-clip dependency entirely).

## Gap 2 — GPT Image 2 generated visuals

Today every reel sits on a *random stock clip*. For a brand account that look is generic. Plan: generate an
**on-brand still per reel with GPT Image 2** (OpenAI, your existing account), animate it to video, then run the
existing overlay/music/publish steps unchanged.

**Recommended approach — generated background, reel stays a reel:**
```
gpt-image-2 (1024x1536 → 1080x1920)  →  ffmpeg zoompan (still → ~7s motion clip)  →  existing overlay → music → publish
prompt = brand visual-style template + this reel's hook/angle
```
- **Minimal disruption:** only the "pick a source clip" step changes; overlay, music, GCS, publish, DB all stay.
- **Distinct brand look** instead of stock; visuals match the hook ("You have a mortgage and a VO2 max" gets a
  purpose-made image, not a random b-roll).
- **Keep product-proof real:** for "Built for Real Life" screen-recording reels, use the real capture, **not**
  a generated image. Generated visuals are for Cyclist Truths / Train Smarter / atmospheric, not for faking the product.

**To build (in ContentGenerator):**
1. New `references/visual-style.md` for streeka_cc — palette, composition, mood, hard do/don'ts → fed into every prompt.
2. A versioned prompt template (pairs with `prompt-engineer-toolkit` in MarketingBrain) so output stays consistent and A/B-testable.
3. A new pipeline step / skill (e.g. `image-background-generator`) calling the OpenAI images API with `OPENAI_API_KEY`, size 1080×1920, cached by hash; recycle mode reuses the cached image.
4. A per-account `config.json` flag (`"image_gen": { "enabled": true, "model": "gpt-image-2", "style_ref": "references/visual-style.md" }`) so structuredsam keeps stock clips and streeka_cc uses generated backgrounds.

**Decisions before I build it:**
- **Image→video** (recommended, reels) vs **static image/carousel posts** (new post type — bigger change, publisher is REELS-only today)?
- Confirm **`gpt-image-2`** is the intended model id / current OpenAI image model, and that the key is your existing OpenAI account.

## Status

| | |
|---|---|
| Strategy (pillars, hooks, captions, conversion guide) | ✅ exists in streeka_cc references |
| Generate→publish engine | ✅ exists (ContentGenerator) |
| **streeka_cc activated in config.json** | ⚠️ Gap 1 — needs IG token + GCS + asset folders (template block added) |
| **GPT Image 2 visuals (animated-reel path)** | ✅ **Built** in ContentGenerator (2026-06-29): `image-background-generator` skill, `--source-clip` on overlay, `image_gen` config flag, `visual-style.md`. Tested offline (dry-run). Needs `pip install openai` + `OPENAI_API_KEY` + model-id confirmation for real spend. |
| Static image / carousel posts | ⬜ Follow-up (publisher is REELS-only today) |
| Research feed | ✅ `last30days` rewired (`/browse`) — can feed weekly angles |

**GPT Image 2 build — what landed in ContentGenerator:**
- `.claude/skills/image-background-generator/` — `generate_background.py` (prompt from `visual-style.md` + hook → GPT Image 2 still → ffmpeg Ken-Burns → 1080×1920/7s/H.264+AAC clip; hash-cached; `--dry-run` placeholder for offline tests) + `SKILL.md`.
- `video-text-overlay/overlay_text.py` — new optional `--source-clip` (overlay onto a supplied clip; random-clip path unchanged).
- `assemble-trial-reels/run_pipeline.py` — generates a background first when `image_gen.enabled`, then overlays onto it.
- `_shared/account_config.py` — parses the `image_gen` block (also fixed `_expand_path("")` → `""`).
- `.config/accounts/streeka_cc/references/visual-style.md` + a `streeka_cc` block in `config.template.json`.
