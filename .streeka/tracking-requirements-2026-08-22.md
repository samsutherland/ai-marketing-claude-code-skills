# Tracking Requirements — Mixpanel + RevenueCat

**Written:** 2026-08-22 · **Status:** draft for Sam · **Supersedes:** nothing yet

Requirements for the tracking rework, written against three tests: can we **see** it, can we
**trust** it, and is it **normalised** enough to join across systems. Every current-state claim
here was queried on 2026-08-22 from Mixpanel project `3711568` and RevenueCat project
`proj1fe1358b`, not assumed.

**Machine-readable schema:** `.streeka/tracking-schema-v2.json` — 33 events, 10 closed
enumerations, every property typed. Authoritative for names, types, and values; this document
explains the reasoning behind them. Generate the tracking API from the JSON.

Companion documents: `.streeka/onboarding-baseline-2026-08-22.md` (the frozen pre-rebuild
line), `streeka-paid-ads/references/attribution.md` (what AdAttributionKit adds).

---

## 1. Why this exists

Three decisions are currently blocked or unreliable because of instrumentation, not because of
missing analysis:

1. **How big is the login drop-off?** Mixpanel says 32%, RevenueCat implies 67%. Both cannot be
   right, and the onboarding rebuild is being aimed at whichever it is.
2. **Why is auth failing?** 83% of auth failures report reason `unknown`.
3. **Can paid acquisition ever pay back?** The CAC ceiling depends on install→trial, which
   depends on an install count that is contested by a factor of two.

The through-line: **no metric that crosses a system boundary can currently be trusted**, because
nothing joins the systems together.

---

## 2. Current state — what is actually broken

### 2.1 There is no join key between Mixpanel and RevenueCat

RevenueCat customer attributes contain `$email`, `$displayName`, `$attConsentStatus`. There is
**no `$mixpanelDistinctId`**, which is the reserved attribute RevenueCat provides for exactly
this purpose. Mixpanel user profiles carry no RevenueCat app user ID and no subscription status.

Consequence: the only join available is email, which exists **only after login**. Every user
lost before `auth_success` — the exact population the rebuild targets — is unjoinable by
construction. This is the root cause of the 34-vs-69 discrepancy being unresolvable by analysis.

### 2.2 Event naming is unnormalised

95 events exist. Among them:

- **29 events** are `Overall Plan Week {N} Expanded` / `Contracted` — one interaction that was
  never parameterised. 31% of the entire event catalogue is a single missing property.
- Duplicate pairs in different cases: `SAMI Opened` / `sami_opened`, `SAMI Message Sent` /
  `sami_message_sent`.
- Three overlapping auth-success events: `auth_success`,
  `Streeka Sign In Success (interactive)`, `Streeka Sign In Success (native password)`.
- Mixed conventions throughout: `Title Case With Spaces`, `snake_case`, and
  `Sentence case sentences` such as `Moved to step in goal setting`.
- **Zero events are marked verified** in the Mixpanel Lexicon. No business context is configured.

### 2.3 Key properties are missing or unusable

| Property | State | Consequence |
|---|---|---|
| `auth_failure.reason` | 43 of 52 events are `unknown` | Cannot diagnose the login failure |
| `auth_started.method` | `undefined` on all 34 users | Cannot tell which login path is failing |
| Any `utm_*` / campaign property | Does not exist on any event | No acquisition source, ever |
| Subscription status on user profile | Does not exist | Cannot segment behaviour by free/trial/paid |

### 2.4 Partially dead instrumentation

`onboarding_stage_viewed` fires for 3 users and `onboarding_stage_committed` for 2, while
`onboarding_step_completed` fires for 55 in the same window. Two parallel onboarding schemes
exist and one is nearly dead. An ordered funnel through the dead one returns zero.

### 2.5 Competing purchase sources

Mixpanel autotrack emits `$ae_iap`. RevenueCat is also a purchase source. Two systems reporting
revenue with different definitions is a guaranteed future argument.

### 2.6 Attribution consent

The sampled RevenueCat customer carries `$attConsentStatus: denied`. IDFA-based attribution is
therefore unavailable for at least some users. This is expected and is why AdAttributionKit,
which does not require ATT consent, is the correct mechanism.

---

## 3. Requirements

Each requirement has an acceptance test. A requirement without a passing test is not done.

### Group A — Identity and joins (foundational; nothing else works without these)

**A1. One user, one ID, across all three systems.**
Set RevenueCat's `$mixpanelDistinctId` reserved attribute to the Mixpanel distinct ID at SDK
initialisation, before any purchase can occur. Set a `revenuecat_app_user_id` user property in
Mixpanel at the same moment.
*Accept:* pick 10 random RevenueCat customers; all 10 resolve to a Mixpanel profile without
using email.

**A2. Anonymous-to-known identity must survive login.**
The pre-login anonymous distinct ID must be aliased to the post-login identity, so a user's
pre-login events remain attached after `auth_succeeded`. Call `identify()` at
`auth_succeeded`, never earlier.
*Accept:* a test user's `app_installed` event and their `trial_started` event appear on one
profile.

**A3. RevenueCat app user ID must not be anonymous once a user logs in.**
Call `logIn()` with the stable Streeka user ID at `auth_succeeded` so RevenueCat stops minting
anonymous customers for the same human.
*Accept:* RevenueCat new-customer count and Mixpanel `app_installed` count reconcile within
10% over a 30-day window. **This is the test that closes the 34-vs-69 question.**

**A4. Subscription state must be visible in Mixpanel.**
Mirror RevenueCat entitlement state onto the Mixpanel user profile (`subscription_status`:
`free` / `trial` / `paid` / `churned`; plus `trial_started_at`, `paid_started_at`,
`churned_at`).
*Accept:* a Mixpanel report can segment any behavioural event by `subscription_status`.

**A5. Acquisition source must be carried onto the user.**
Store the AdAttributionKit source identifier (and its conversion window / tier) as a user
property when a postback is received, and set an `acquisition_source` property
(`organic` / `paid_search` / `paid_social` / `referral`) at first open.
*Accept:* trial starts can be broken down by `acquisition_source` in Mixpanel.

### Group B — Visibility (the trigger points that must exist)

**B1. Every step of the login wall must be individually observable**, because it is the first
screen and the current prime suspect. See the event spec in section 4.

**B2. `auth_failed.reason` must be a closed enumeration and must never be `unknown`.**
Every failure path maps to a named reason. If an unexpected error occurs, emit
`reason: unexpected_error` **plus** `error_code` and `error_domain` carrying the underlying
platform error.
*Accept:* over a 7-day window, fewer than 5% of `auth_failed` events carry
`reason: unexpected_error`, and every one of those has a populated `error_code`.

**B3. Abandonment must be distinguishable from failure.**
A user who gives up and a user who is rejected are different problems. Both must be recorded,
with the step they occurred on.
*Accept:* `auth_abandoned` and `auth_failed` counts can be reported separately per step.

**B4. Every funnel step must fire for every user who reaches it**, with no parallel schemes.
Retire one of the two onboarding event families (section 2.4).
*Accept:* an ordered funnel through all onboarding steps shows no step at 0 users.

**B5. Time-on-step must be measurable** for auth and onboarding steps, via a
`seconds_on_step` property on step-completion and abandonment events.
*Accept:* median seconds per step is reportable.

### Group C — Trust (a number is believable)

**C1. One metric, one owner.** See the source-of-truth matrix in section 5. Reporting must
never take a metric from a system that does not own it.
*Accept:* the matrix is written into `marketing-os/measurement.md` and referenced by any
document quoting a number.

**C2. Purchases come from RevenueCat only.** Disable Mixpanel `$ae_iap` autotrack, or mark it
dropped in the Lexicon. Mixpanel's `trial_started` and `subscription_started` events exist for
funnel joins, not for revenue reporting.
*Accept:* `$ae_iap` no longer appears in new data, or is flagged dropped.

**C3. Every event carries a schema version.**
A `tracking_schema_version` property (integer, incremented on any breaking tracking change) on
every event. **This is the requirement that makes the onboarding rebuild measurable** — it lets
any later comparison filter to one schema instead of silently mixing definitions.
*Accept:* every event in the new build carries it; the value changes when the schema changes.

**C4. Every event carries app version and build.** Already present via `$app_version_string`
and `$app_build_number`. Confirm it survives the rework.
*Accept:* both are present on 100% of events.

**C5. Events must survive backgrounding and network loss.** Flush on background; queue and
retry on failure.
*Accept:* airplane-mode test — events recorded offline appear after reconnection.

**C6. The Lexicon must be curated.** Every shipped event marked verified, described, and owned.
Every retired event marked hidden or dropped. Unverified events are treated as untrusted.
*Accept:* zero unverified events in the new schema; all legacy events hidden or dropped.

**C7. Tracking changes must be recorded as events in their own right.** A dated note in
`marketing-os/measurement.md` for every schema change: what changed, which release, which
schema version.
*Accept:* the note exists before the release ships.

### Group D — Normalisation

**D1. One naming convention: `snake_case`, `object_action`, past tense.**
`auth_succeeded`, not `Streeka Sign In Success (native password)`.
*Accept:* every event in the new schema matches `^[a-z][a-z0-9_]*$` and reads object-then-verb.

**D2. Parameterise, never enumerate.** Anything that varies is a property, not a new event
name. The 29 `Overall Plan Week N` events collapse to one `plan_week_toggled` with
`week_number` and `state`.
*Accept:* no event name contains a number, a week, a step index, or a variant label.

**D3. Property names and value sets are shared across events.** `method`, `step`, `reason`,
`entry_point`, `provider`, `placement` mean the same thing and draw from the same value set
wherever they appear.
*Accept:* a single data dictionary exists; each property has one type and one enumeration.

**D4. Enumerations are closed and lowercase.** No free text in a property used for grouping.
*Accept:* every grouping property has a documented allowed-value list.

**D5. Product vocabulary matches the business.** Use `trial_started`, not `paywall_converted` —
the latter describes a screen, not the thing being counted, and it is the metric the CAC
ceiling is expressed in.
*Accept:* event names match the vocabulary used in `marketing-os/` documents.

---

## 3a. Implementation constraints — read before writing code

**Stack: Flutter.** Confirmed 2026-08-22 — all events report `mp_lib: flutter`, on iOS, iPadOS
and Android from one codebase. That means:

- One Dart tracking layer covers all platforms. **Build a single typed API** — one generated
  Dart class per event, with required properties as named constructor arguments — rather than
  loose `track("name", {...})` calls. A misspelled event name should fail at compile time, not
  appear in the Lexicon two weeks later. This is the single change that stops section 2.2 from
  happening again.
- Generate that API from `.streeka/tracking-schema-v2.json`, which is the machine-readable
  version of section 4. **The JSON is authoritative for names, types, and allowed values.** If
  it disagrees with this document, the JSON wins.
- `mixpanel_flutter` and `purchases_flutter` are the relevant packages.
- **AdAttributionKit has no first-party Flutter binding.** It is an iOS-native framework and
  needs a platform channel or a plugin wrapper. Budget for that separately; it is not a
  configuration change. See `streeka-paid-ads/references/attribution.md`.

### Migration rule — this one is load-bearing

**Dual-fire.** Emit both the legacy event and its replacement for at least one full release.
Do not delete any legacy emit site until the comparison window in
`.streeka/onboarding-baseline-2026-08-22.md` has closed.

The onboarding rebuild is being measured against a frozen pre-rebuild baseline built on the
*old* event names. Deleting them in the same release destroys the only comparison that can tell
whether the rebuild worked. The mapping table is in the JSON under `retired_events.mappings`.

### Do not change without asking

- **RevenueCat product, offering, or entitlement configuration.** Pricing and packaging are
  live and customer-facing. Analytics work must not touch them.
- **Paywall placement identifiers**, unless the old value is preserved in the mapping. They are
  the join between paywall views and revenue.
- **The trial length or paywall logic.** This is an instrumentation change, not a product one.
- **Anything in `marketing-os/`.** That is the marketing operating state, not app config.

### Ask before assuming

- The stable Streeka user ID to pass to RevenueCat `logIn()` and Mixpanel `identify()` — there
  must be exactly one, and this document does not know what it is.
- Whether `$ae_iap` autotrack is disabled at the SDK level or suppressed in the Lexicon.
- Which `step_id` values the rebuilt onboarding will use. They are free-form strings by design,
  but they must be stable across releases or every funnel breaks on the next rework.

## 4. The trigger points — canonical event spec

Required properties in **bold**. Every event additionally carries `tracking_schema_version`,
`app_version`, `build_number`, `platform`.

### Acquisition and session

| Event | Properties | Fires when |
|---|---|---|
| `app_installed` | **platform**, **acquisition_source**, attribution_source_id | First launch after install, before any gate |
| `app_opened` | **is_first_open**, seconds_since_last_open | Every foreground |

### Auth — the login wall

| Event | Properties | Fires when |
|---|---|---|
| `auth_screen_viewed` | **entry_point** | The login wall is displayed |
| `auth_started` | **method**, **entry_point** | User begins an auth attempt |
| `auth_step_viewed` | **step**, **method**, **step_index** | Each step is displayed |
| `auth_submitted` | **step**, **method** | User submits a step |
| `auth_failed` | **step**, **method**, **reason**, error_code, error_domain | An attempt is rejected |
| `auth_abandoned` | **step**, **method**, **seconds_on_step** | User leaves without completing |
| `auth_succeeded` | **method**, **is_new_user** | Identity established |

`method`: `native_password`, `apple`, `google`, `email_code`
`step`: `email`, `password`, `code`, `name`, `consent`
`reason`: `invalid_credentials`, `invalid_code`, `code_expired`, `account_exists`,
`account_not_found`, `network_unavailable`, `server_error`, `rate_limited`, `unexpected_error`

### Onboarding

| Event | Properties | Fires when |
|---|---|---|
| `onboarding_started` | **entry_point** | First onboarding screen after auth |
| `onboarding_step_viewed` | **step_id**, **step_index**, **step_name** | Each step displayed |
| `onboarding_step_completed` | **step_id**, **step_index**, **seconds_on_step** | Step completed |
| `onboarding_step_skipped` | **step_id**, **step_index** | Step skipped |
| `onboarding_abandoned` | **last_step_id**, **last_step_index** | Exit before completion |
| `onboarding_completed` | **steps_total**, **duration_seconds** | Final step completed |

### Activation

| Event | Properties | Fires when |
|---|---|---|
| `wearable_connection_started` | **provider** | Connection flow begins |
| `wearable_connected` | **provider** | Connection succeeds |
| `wearable_connection_failed` | **provider**, **reason** | Connection fails |
| `wearable_connection_skipped` | **provider** | User skips |
| `plan_setup_started` | **entry_point** | Plan setup begins |
| `plan_generated` | **goal_type**, **weeks**, **hours_per_week** | Plan created |
| `plan_generation_failed` | **reason** | Generation fails |
| `plan_viewed` | **source** | Plan displayed |

`provider`: `garmin`, `wahoo`

### Monetisation — mirrors of RevenueCat, for funnel joins only

| Event | Properties | Fires when |
|---|---|---|
| `paywall_shown` | **placement**, **offering_id** | Paywall displayed |
| `paywall_dismissed` | **placement**, **seconds_shown** | Dismissed without purchase |
| `trial_started` | **product_id**, **price**, **currency** | Trial begins |
| `subscription_started` | **product_id**, **price**, **currency**, **from_trial** | Paid begins |
| `subscription_cancelled` | **product_id**, **days_active** | Cancellation registered |
| `subscription_expired` | **product_id**, **days_active** | Access ends |

### Engagement

| Event | Properties | Fires when |
|---|---|---|
| `sami_opened` | **entry_point** | Chat opened |
| `sami_message_sent` | **message_index**, **session_message_count** | User sends a message |
| `workout_logged` | **source**, **workout_type** | Workout recorded |
| `plan_week_toggled` | **week_number**, **state** | Replaces the 29 `Overall Plan Week N` events |

---

## 5. Source-of-truth matrix

| Metric | Owner | Never take from |
|---|---|---|
| App Store downloads | App Store Connect | Anything else |
| Installs / new customers | RevenueCat | Mixpanel |
| In-app funnel steps and drop-off | Mixpanel | RevenueCat |
| Trial starts | **RevenueCat** (Mixpanel mirrors for joins) | Mixpanel alone |
| Trial → paid conversion | RevenueCat | Mixpanel, AdAttributionKit |
| MRR, revenue, churn, LTV | RevenueCat | Mixpanel, `$ae_iap` |
| Acquisition source | AdAttributionKit | Self-reported anything |
| Ad spend and delivery | Ad platform | RevenueCat |
| Cost per trial start | Ad platform spend ÷ RevenueCat trial starts | A single system |

Where two systems must agree, **A3's 10% reconciliation test is the standing check.** If they
drift beyond it, the tracking is broken and the numbers are quarantined until it is fixed.

---

## 6. Priority

Ordered by what unblocks the most, not by effort:

1. **A1, A3** — the join key and non-anonymous RevenueCat IDs. Closes the 34-vs-69 question,
   which currently blocks the paid-acquisition decision entirely.
2. **B2** — classify `auth_failed.reason`. Cheap, and the login rebuild is being designed
   without knowing why login fails.
3. **C3** — `tracking_schema_version`. Small, and it is the only thing that makes the
   before/after on the onboarding rebuild interpretable.
4. **B1, B3, B5** — full auth and onboarding step instrumentation.
5. **A4, A5** — subscription state and acquisition source on the profile.
6. **D1-D5, C6** — the naming rework and Lexicon cleanup. Largest, least urgent, but it is the
   thing that stops this document being needed again in six months.

Items 1-3 are small and would meaningfully change what is knowable. If only part of this gets
done before the rebuild ships, do those three.

---

## 7. Out of scope

- Web / marketing site analytics. This document covers the app only.
- Server-side event forwarding to ad platforms — covered in
  `streeka-paid-ads/references/setup.md`.
- Data retention, residency, and consent policy. Noted only that Mixpanel is on the EU
  endpoint (`eu.mixpanel.com`) and that ATT consent is denied for at least some users.
