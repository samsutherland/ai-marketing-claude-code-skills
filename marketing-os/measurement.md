# Measurement: where each number comes from

Always take performance numbers from these sources, not from figures written into plans or
old documents. Weekly reports go in `reports/` and use the same sources.

## Sources

| Area | Source of truth | How to reach it | Notes |
|---|---|---|---|
| Revenue, MRR, subscriptions, trials | RevenueCat (project `proj1fe1358b`) | RevenueCat connector | Use AUD. Days are UTC. |
| New people (first app open) | RevenueCat "New Customers" | RevenueCat connector | Counts everyone who opens the app, paying or not |
| In-app behaviour (onboarding, paywall, SAMI, wearables) | Mixpanel project "Streeka" (`3711568`, EU) | Mixpanel connector | Events are unverified; no Lexicon descriptions yet |
| Instagram: StructuredSam and streeka.cc | Local SQLite, filled daily by `com.streeka.metrics` / `com.structuredsam.metrics` | `~/.structuredsam/accounts/structuredsam/reels.db`, `~/.streeka_cc/accounts/streeka_cc/reels.db` (tables `account_daily`, `reels`) | Instagram keeps account-level data ~30 days; the daily job must keep running. Tokens expire 15 Feb 2027 |
| Apple Ads spend, impressions, taps, installs | Apple Ads API (free), account `26386890` | `/usr/local/bin/python3 marketing-os/scripts/apple_ads_report.py --start YYYY-MM-DD --end YYYY-MM-DD` | Credentials in `~/.config/streeka/apple-ads/` (outside the repo). Read-only |
| Which ads lead to trials and paid subscriptions | RevenueCat attribution | RevenueCat charts segmented by `attribution_campaign` or `attribution_keyword` | Free, already on. On 9–19 Dec it matched Apple's US and UK installs (3 each); the one AU install was not tagged |

Paid tools are not used. Opus Growth and Supermetrics were tried and dropped on 20 Dec 2026
because every source they offered has a free route.

## Not connected yet (free routes)

- **Website traffic and SEO:** the Google Analytics 4 Data API and the Search Console API, through
  one Google service account given read access to both.
- **Meta Ads** (when spend starts): Meta's own connector, `https://mcp.facebook.com/ads`.
- **App Store Connect / Google Play** (downloads, store page conversion, ratings): an App Store
  Connect API key and a Play Console service account.

## Key events in Mixpanel

| Funnel step | Event |
|---|---|
| Opened app | `app_open` |
| Started onboarding | `onboarding_stage_viewed` |
| Finished onboarding | `onboarding_handoff` |
| Connected a wearable | `wearable_connected` |
| Plan created | `plan_generated` (failures: `plan_generation_failed`) |
| Saw paywall | `paywall_shown` |
| Converted at paywall | `paywall_converted` |
| Used SAMI | `SAMI Opened` (also logged as `sami_opened`, so don't add the two together) |

## Known issues (as of 20 Dec 2026)

- **Mixpanel and RevenueCat disagree on conversions.** On 13–19 Dec, `paywall_converted` had 2
  people but RevenueCat recorded no trials or subscriptions. RevenueCat is the source of
  truth for money and trials until this is explained.
- **RevenueCat shows 7 active trials** every week since early November, with no new trials since
  the week of 25 Oct. Check whether these are real customers.
- **streeka.cc per-reel engagement** (likes, shares, saves) is 0 for early-December reels even
  where reach is recorded. Treat that account's per-reel engagement as unreliable until checked.
- Duplicate Mixpanel events exist in two naming styles (`SAMI Opened` / `sami_opened`,
  `SAMI Message Sent` / `sami_message_sent`).
