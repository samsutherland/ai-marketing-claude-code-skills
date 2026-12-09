# Setup — connectors and instrumentation

Two separate jobs. The connectors are an afternoon. The instrumentation is the real work and
is what decides whether paid spend can be judged at all.

## 1. Claude Ads engine — already cloned

`claude-ads/` is a clone of `AgriciDaniel/claude-ads`. It is read-only by default and its
mutation gate refuses writes without an approved plan and declared ceilings. Leave both
defaults alone.

Two housekeeping notes:

- It is a **nested git repository** inside MarketingBrain. Add `claude-ads/` to `.gitignore`
  or convert it to a submodule, otherwise it will confuse commits here.
- The plugin install route (`/plugin marketplace add …`) is the alternative to the clone.
  Running both installs the same skills twice under different names. Pick one.

Its own setup flow (`/ads setup`) writes a brand and account profile. Feed it from
`marketing-os/context.md` rather than answering its intake questions from scratch, and give
it the economics from `economics.md` as the KPI profile. It must never be given a credential
value — it stores secret *presence* and a reference only.

## 2. Meta Ads connector

Prerequisites Sam must have: a Meta Business Portfolio, an ad account inside it, and a
Facebook Page for Streeka. A personal profile with no Business Portfolio cannot run this.

Add the connector in Claude — Customize → Connectors → Add custom connector, URL
`https://mcp.facebook.com/ads`, then authenticate with the profile that holds the ad account.

Verify read-only before anything else:

> "Using Meta Ads, list the ad accounts I can access."

If no ad account appears, the Business Portfolio is the problem, not the connector.

## 3. Apple Search Ads — consider before Meta

Streeka sells an iOS subscription. Apple Search Ads captures people already searching the App
Store for a cycling coach, which is intent Meta has to manufacture. It also attributes
installs natively without any SDK work, which is exactly the gap that blocks Meta.

Claude Ads ships an `ads-apple` skill for it. On a $600 test budget, App Store search is the
more likely first channel to clear the CAC ceiling in `economics.md`. Raise this before
defaulting to Meta because the guide said Meta.

## 4. Instrumentation

**AdAttributionKit is being added to the app (Sam, 2026-08-22).** That is the right framework
and it closes the measurement gap. What it returns at Streeka's volume is documented in
`attribution.md` — read that before designing anything around it, because the privacy tiering
withholds more than most write-ups admit.

The app-side work, in order:

1. **Implement AdAttributionKit with the conversion value schema in `attribution.md`.** The
   schema matters more than the integration: six bits, one shot, and the tier may downgrade it
   to three buckets. Encode the deepest funnel step reached, and lock the first postback when
   a trial starts.
2. **Opt in to receive a copy of the winning postback** at a Streeka endpoint, by specifying
   the server endpoint in the app's information property list. This is what makes the data
   Streeka's rather than something read out of an ad account.
3. **Resolve the install-count discrepancy** — RevenueCat 69 new customers in 28 days against
   Mixpanel 33 first opens in 30. See `economics.md`. Still unresolved, still the number that
   decides whether paid acquisition is viable at all, and AdAttributionKit does not settle it.
4. **Forward subscription events to the ad platform.** RevenueCat supports attribution and
   integrations that pass trial and purchase events onward; confirm what the current plan
   includes in the RevenueCat dashboard before relying on it. This is the complement to
   AdAttributionKit, not a substitute — it carries the revenue truth that postbacks coarsen.
5. **Set a campaign property on install in Mixpanel** and carry it through to
   `paywall_converted`, so the funnel can be read per source in a tool that is already trusted
   here and is not subject to Apple's tiering.

Steps 1 to 3 are enough to run a probe with a real readout.

## 5. Test the whole loop before spending

Ask, in one session, with the connectors live:

> "Read the last 30 days from RevenueCat and Mixpanel, read my Meta ad accounts, and tell me
> the cost per trial start. If you cannot compute it, say exactly which link is missing."

The correct answer today is that it cannot be computed. When that answer changes, the system
is ready to spend.
