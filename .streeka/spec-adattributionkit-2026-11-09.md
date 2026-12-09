# Spec: AdAttributionKit in the Streeka iOS app

**For:** a coding agent working in the Streeka app repo
**Owner:** Sam · **Written:** 2026-11-09
**Background (read if a decision isn't covered here):** MarketingBrain `streeka-paid-ads/references/attribution.md`

## Goal

When Streeka runs paid ads, measure **cost per trial start** by ad concept, from data that
Streeka holds itself. Trial start is the event that matters. Everything else is supporting.

## Scope

In:
1. Report conversion values from the app through AdAttributionKit, using the schema below.
2. Opt in to receive a copy of the winning postback at a Streeka endpoint.
3. A minimal endpoint that receives and stores those postbacks.

Out: Android (AdAttributionKit is iOS only), ad network SDKs, Meta SDK, any change to the
paywall or onboarding, and the Mixpanel install-count fix (in progress separately).

## Before writing code

- **Verify the API against Apple's current AdAttributionKit documentation.** Do not work from
  memory. Confirm: the minimum iOS version, the conversion-value update API with
  `lockPostback`, the Info.plist key for the postback-copy endpoint, and the exact
  well-known path the endpoint must serve. Also confirm how it interacts with SKAdNetwork.
  Put the verified names, with doc links, in the PR description.
- **Map the schema to real app events.** Onboarding was rebuilt in early November 2026. The
  step names below come from the old flow. Find the actual events or state transitions in
  the code for each step, and say in the PR which one you used. If a step no longer exists,
  drop it and keep the numbering increasing.
- **Check the trial length** in the store configuration or RevenueCat. Window 3 assumes the
  trial ends between day 8 and day 35.

## Conversion value schema

There are three windows, counted from first launch. **Only ever raise a value within a
window; never lower it.** Report each step once, when it first happens.

### Window 1, days 0–2: furthest step reached

| Fine | Step | Coarse |
|---:|---|---|
| 0 | Installed, not signed in | low |
| 1 | Sign-in complete | low |
| 2 | Onboarding complete | medium |
| 3 | First plan generated | medium |
| 4 | Paywall shown | medium |
| 5 | **Trial started** | high |
| 6 | Trial started and wearable connected | high |

**At value 5, lock the window-1 postback** (`lockPostback: true`). This brings the signal in
up to two days earlier. **Never lock before 5**, because an early lock throws away that user's
trial-start signal. Once trial starts, a value of 6 can't be sent after the lock, so 6 only
applies if the wearable is connected before or at the moment the trial starts. Either accept
that, or explain in the PR why you chose differently.

Trial start = the RevenueCat purchase callback confirming an active trial entitlement. Don't
use the paywall button tap.

### Window 2, days 3–7: coarse only

- low: no session since day 2
- medium: at least one session
- high: at least one session and still in trial

### Window 3, days 8–35: coarse only

- low: trial expired without converting
- medium: trial converted to paid
- high: converted and still active after day 30

Windows 2 and 3 need the app to update the value when it next runs during that window.
Decide them from the RevenueCat customer info that's already in the app. Don't add a new
backend call.

## Postback copy endpoint

- Declare the endpoint domain in Info.plist. Use the key confirmed above.
- Serve the well-known path Apple specifies on that domain, over HTTPS, accepting POST.
- Store **every postback raw** (the full JSON body plus a received-at timestamp), append-only.
  Don't transform it on the way in. Verify the signature if Apple's docs give a
  straightforward method; otherwise store it with `verified: false` and say so in the PR.
- Always return 200 quickly.

**The endpoint itself is built separately**: see `spec-attribution-postback-endpoint-2026-11-11.md`.
In this repo, only declare its domain in Info.plist once Sam has confirmed it.

**Hosting: in `streekaAPI` (recommended 2026-11-11; confirm with Sam).** Follow the Garmin webhook pattern
that's already there:
- One new HTTP-triggered Function, POST, `AuthorizationLevel.Anonymous`.
- Add its path to `excludedPaths` in `infra/easyAuthConfig.bicep`. Apple sends no auth header,
  so without this, Easy Auth returns 401.
- Expose it through APIM without a subscription key. The Function app only accepts traffic
  from APIM.
- Apple requires the well-known path at the **root** of the domain declared in Info.plist,
  not under `/api/` or an APIM suffix. Prefer a custom domain such as `api.streeka.com` pointed
  at APIM over the `azure-api.net` host. The domain is compiled into the app, so changing it
  later means an app release. Confirm the domain with Sam before you build it in.
- Store each postback in the Azure Storage account the API already uses: one table row or
  blob per postback, raw body plus timestamp. Don't add it to the SQL database.
- Point the test postback at the test environment first, then prod.

## Instrumentation hygiene

- Log each conversion-value update to Mixpanel as `attribution_value_updated` with `window`,
  `fine`, `coarse` and `locked`, so you can check in Mixpanel what the app sent.
- Every update call must fail silently and never block the UI or the purchase flow.

## Done when

1. A debug build shows the right fine value at each step through a fresh install → trial,
   and `locked: true` at trial start (seen in the Mixpanel events or the debug log).
2. Apple's AdAttributionKit testing tools produce a test postback, it reaches the endpoint
   and gets stored. Use Developer settings on the device or the Xcode testing route, whichever
   the docs currently describe.
3. A short note in the PR covers: the API names and links you verified, the event mapping
   per step, the trial length, the endpoint location, and anything in this spec you changed
   and why.

## Constraints

- Don't add any third-party attribution SDK.
- No IDFA or ATT prompt. AdAttributionKit doesn't need either.
- Don't ship to the App Store without Sam's sign-off.
