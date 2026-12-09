# Streeka Measurement

**Status:** Canonical measurement wiring
**Last updated:** 2026-08-09

Where Streeka's marketing numbers actually come from. Read this before asserting any
performance claim. Do not quote reach, engagement, or funnel numbers from `state.md`,
campaign records, or `.streeka/` documents when this pipe can be queried directly.

## Source of truth

Instagram performance lives in the `ContentGenerator` repository, not this one:

    /Users/samsutherland/git/ClaudeCode/ContentGenerator

It holds the publishing pipeline, the Instagram Graph API tokens, and a SQLite database
per account. MarketingBrain reads those databases. It does not copy them and does not own
them.

| Account | Handle | Database |
|---|---|---|
| `structuredsam` | @structuredsam | `~/.structuredsam/accounts/structuredsam/reels.db` |
| `streeka_cc` | @streeka.cc | `~/.streeka_cc/accounts/streeka_cc/reels.db` |

`dearlouise` also appears in that config. It is not a Streeka account. Ignore it.

## Refreshing the data

From the `ContentGenerator` directory:

    python3 .claude/skills/instagram-metrics/scripts/pull_metrics.py --account <account>
    python3 .claude/skills/instagram-metrics/scripts/pull_account_metrics.py --account <account> --days 30

Run them one after the other; they cannot hold the same database at once.

## Tables

**`reels`** — one row per published post. Trustworthy columns after 2026-08-09:
`published_at`, `title`, `hook_template`, `angle`, `mode`, `reach`, `shares`, `saved`,
`comments_count`, `likes`, `permalink`.

**`mode` separates the two content lines and is the column most worth grouping by.**
`growth` and `conversion` are the machine's own posts. **`manual` is Sam's hand-made
content**, discovered from the account rather than recorded at publish time, and marked
`batch='discovered'`. Before 2026-08-30 hand-made posts were not in this table at all.

**`account_daily`** — one row per day: `reach`, `profile_views`, `accounts_engaged`,
`total_interactions`, `website_clicks`, `followers`.

**`hook_performance`** — aggregates by hook template. Its `avg_views` and `follow_rate`
columns predate the repair and are built on the compromised data. Recompute from `reels`
rather than trusting them.

## Known limits — read before drawing conclusions

- **Hand-published posts are now visible, from 2026-08-30.** `pull_metrics.py` used to take
  its media IDs from the `reels` table, so it only ever measured what the pipeline itself
  published. Anything Sam posted by hand reached neither the database nor any report built on
  it — and on 2026-08-30 that produced a confident claim that three published reels were still
  sitting unpublished. The puller now lists the account's media first and inserts what it has
  not seen. **This also means MarketingBrain has no record of what has been posted by hand
  except this database.** Draft files in `.streeka/` keep a `Status:` line that nobody updates
  after posting; do not read publication status from them.
- **`views` is not views.** From roughly 2026-04-16 the puller stored `reach` in the
  `views` column. Treat any pre-2026-08-09 `views` figure as reach, and prefer the `reach`
  column now that it exists.
- **`follows` stops at 2026-04-16. `profile_visits` and `link_clicks` were never
  populated.** The API withdrew per-media support for them. Do not attempt to attribute
  follows or profile visits to an individual post; the data does not exist and cannot be
  recovered.
- **Account-level history is roughly 30 days and cannot be backfilled.** If
  `pull_account_metrics.py` does not run at least monthly, that month is gone for good.
  This is the most fragile part of the pipe.
- **Tokens expire every 60 days** and used to fail silently. Both scripts now check the
  token first and exit loudly. The `dearlouise` token died on 2026-07-13 and nothing
  reported it for four weeks — assume the same can happen here.
- **No trial or paid conversion attribution exists.** `website_clicks` is the furthest
  down the funnel this pipe reaches. Anything past that is inference, and must be labelled
  as inference.

## The funnel to watch

    reach  ->  profile_views  ->  website_clicks  ->  (unmeasured: trial starts, paid)

Per-reel numbers say which hook earned attention. Account-level numbers say whether that
attention reached the profile and the link. A trial reel that earns reach but moves no
profile views has not done its job, however well it performed as a post.
