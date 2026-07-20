# @streeka.cc — pointer

**The streeka.cc content strategy and the posting automation already live elsewhere — not here.**
Don't rebuild them in MarketingBrain.

## Source of truth

| What | Where |
|---|---|
| **Content strategy** (pillars, hook library, caption templates, conversion guide, weekly OS) | `~/git/ClaudeCode/ContentGenerator/.config/accounts/streeka_cc/references/` |
| **Production + publishing engine** (generate → overlay → music → GCS → IG publish → reels.db) | `~/git/ClaudeCode/ContentGenerator/.claude/skills/` (`trial-reel`, `conversion-reel`, `assemble-trial-reels`, `instagram-trial-reel-publisher`, `instagram-metrics`) |
| **Brand knowledge** (positioning, features, voice, campaigns) | `../.streeka/` (this repo) |

The streeka_cc references already define 3 pillars — **Cyclist Truths** (reach), **Train Smarter** (authority),
**Built for Real Life** (conversion, incl. product-proof screen recordings) — plus 10 hook templates and a full
operating system. That is the canonical strategy.

## MarketingBrain's role for streeka.cc

MarketingBrain is the **upstream brand brain**, not the IG execution layer:
- `.streeka/` holds positioning, the features list, campaigns, voice — the raw material the ContentGenerator
  references are built from.
- The marketing **skills** here (`last30days`, `content-strategy`, `marketing-psychology`, etc.) are for
  research and planning that *informs* the streeka_cc references — e.g. a weekly `/last30days` scan feeding new
  "Train Smarter" angles or "The Feed" reactions.

When strategy changes, edit the **ContentGenerator references**, then reflect anything brand-wide back into
`.streeka/`. Don't keep a second pillar doc here.

## Open work

See [automation-pipeline.md](automation-pipeline.md) — the two real gaps: **activating streeka_cc in
ContentGenerator's `config.json`**, and **adding GPT Image 2 generated visuals** to the reel pipeline.

*(`instagram/` in this repo is StructuredSam, a separate account. A third account, `dearlouise`, also exists in
ContentGenerator.)*
