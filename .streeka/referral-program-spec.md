# Streeka Referral Program — Implementation Spec

**Status:** Approved design, ready to implement
**Date:** 2026-07-17
**Audience:** Coding agent working in the Streeka app + backend codebase. This doc is self-contained; verify the items in §12 against the actual codebase before writing code.

---

## 1. Summary

Two-sided referral program: **"Give a month, get a month."**

- Every user gets a shareable, memorable referral code (e.g. `SAM-RIDES`).
- A new user who enters a code gets an **extended free trial** (4 weeks instead of the standard 2).
- The referrer gets a **free month**, granted **only when the referred friend converts to paid**.
- The referrer's free month is fulfilled **server-side with zero user action**: iOS via App Store Server API renewal-date extension, Android via Google Play billing deferral. The user never cancels, redeems, or re-subscribes — their next charge just moves out.

Explicitly ruled out (do not build): App Store offer codes (no Android equivalent), cash payouts, points/rewards catalogs.

Initial rollout is a **pilot scoped to the Bowral Classic campaign cohort** behind a feature flag (§11).

## 2. Definitions

| Term | Meaning |
|---|---|
| Referrer | Existing user whose code was entered |
| Referred user | New user who entered a code within the attribution window |
| Attribution | A `referral` record linking referred user → referrer |
| Conversion | Referred user's **first successful paid charge** (trial ended and money moved, or direct purchase) |
| Credit | 30 days of earned-but-not-yet-applied free subscription time for the referrer |
| Fulfillment | Applying banked credits by pushing the referrer's next billing date out via the store APIs |

## 3. User-facing behavior

### 3.1 Referrer

- Every account gets a referral code at signup (backfill existing users on first app open after release).
- Code is visible in **Settings → "Refer a mate"** screen with: the code, a native share sheet (share link that pre-fills the code), and a status list ("2 mates joined · 1 converted · next bill moved to 14 Sep").
- When a referred friend converts, the referrer gets a push + email: *"Your mate's in. We've pushed your next bill back a month — new renewal date {date}."*

### 3.2 Referred user

- Code entry field appears in **onboarding** (skippable, low-key — one screen or a field on the account-creation step) **and** in **Settings**, available until **14 days after account creation**. After 14 days the entry point disappears.
- On valid entry: trial is extended to 4 weeks total, confirmation UI: *"Code accepted — your free trial is now 4 weeks."*
- On invalid/expired/own-code entry: inline error, no dead ends.
- Share links (`https://streeka.cc/r/{CODE}` or app deep link) open the app/store and pre-fill the code through install (use the existing deep-link/deferred-deep-link infra if present; otherwise clipboard-based pre-fill is acceptable for v1).

## 4. Reward rules (the state machine)

```
referral:  attributed ──(friend's first paid charge)──▶ converted ──▶ credit issued
                      └─(friend refunds first charge before fulfillment)─▶ revoked

credit:    banked ──(fulfillment worker, §6)──▶ applied
                 └─(12 months unfulfilled)──▶ expired
```

Rules:

1. **Credit = 30 days**, issued to the referrer at the referred user's conversion. One credit per referred user, ever.
2. **No credit on signup or trial** — only on first paid charge.
3. **Clawback:** if the referred user's first charge is refunded/charged back before the credit is applied, revoke the credit. If already applied, take the loss but increment the referrer's fraud score (§7).
4. **Cap: 6 rewarded months (180 days) per referrer per rolling 365 days.** Credits earned beyond the cap are recorded but marked `over_cap` (visible in the ledger, not fulfilled; product may later add overflow rewards — out of scope).
5. **Credits expire 12 months after issue** if never applicable (e.g. referrer churned and never returned).
6. Referrers still in their own free trial **can earn** credits (banked) but fulfillment waits until they have ≥1 paid period (Apple eligibility requirement, applied on both platforms for parity).

## 5. Data model

Adapt names/types to the existing backend conventions. Minimum viable schema:

```
referral_codes
  user_id (unique)   code (unique, uppercase)   created_at

referrals
  id   referrer_user_id   referred_user_id (unique)   code_used
  status: attributed | converted | revoked
  attributed_at   converted_at   store_platform (ios|android)
  conversion_transaction_id      -- store transaction of first paid charge

reward_credits            -- append-only ledger
  id   referrer_user_id   referral_id (unique)   days (30)
  status: banked | applied | expired | revoked | over_cap
  issued_at   applied_at   fulfillment_id

fulfillments              -- one row per store API call
  id   user_id   platform   days_applied   credit_ids[]
  store_request_id         -- Apple requestIdentifier / Play request ref
  status: pending | succeeded | failed
  created_at   completed_at   failure_reason
```

Also track per-user: `apple_extensions_used` — derivable from `fulfillments` (count of succeeded iOS fulfillments in trailing 365 days); no separate table needed.

### 5.1 Code generation

- Format: `{NAME}-{WORD}` — first name (sanitized, A–Z only, ≤8 chars) + a word from a curated cycling-flavored wordlist (`RIDES`, `CLIMBS`, `ROLLS`, `SPINS`, …). Fall back to `{NAME}-{4 digits}` on collision, fully random `STREEKA-{6 alphanumeric}` if no usable name.
- Case-insensitive matching; store uppercase; strip whitespace/hyphens on lookup (accept `samrides`, `SAM-RIDES`, `sam rides`).
- Run generated codes through a profanity blocklist.
- Codes are permanent (never rotate; regeneration only via support tooling).

## 6. Fulfillment (the core mechanism)

A **fulfillment worker** (scheduled job, e.g. hourly) scans for users with `banked` credits and applies them. **All store calls are backend-only.** Never trust the client for reward state.

### 6.1 Eligibility check (both platforms)

Fulfill only if the referrer's subscription is **active, auto-renewing, and has ≥1 paid period**, and is not in billing retry/grace. Otherwise leave credits banked.

### 6.2 Coalescing policy

When fulfilling, sum **all** currently banked credits into a single extension, capped at **90 days per call**. Remainder stays banked for the next slot. Rationale: Apple allows at most 2 extensions per subscriber per 365 days, so calls are a scarce resource — never spend one on less than everything banked.

- **iOS slot check:** count succeeded Apple extensions in trailing 365 days; if ≥2, bank until a slot frees (worker naturally retries).
- **Android:** Google has no equivalent hard cap, but apply the identical policy (max 2 deferrals per 365 days, 90-day coalescing) so program behavior is platform-identical.

### 6.3 iOS — App Store Server API

- Endpoint: `PUT /inApps/v1/subscriptions/extend/{originalTransactionId}` with `extendByDays` (1–90), `extendReasonCode: 3` (customer-satisfaction/other — verify current enum), unique `requestIdentifier` (store as `store_request_id`; makes retries idempotent).
- Auth: ES256 JWT signed with an App Store Connect API key (In-App Purchase key role). If keys already exist for server notifications, reuse the infra.
- Constraints (verified against Apple docs 2026-07): max 90 days/extension; max 2 extensions per subscriber per 365 days; subscription must be active with ≥1 paid period; extension period doesn't count toward the 1-year-commission clock; Family Sharing extends automatically.
- On success, Apple emits a `RENEWAL_EXTENDED` server notification — reconcile fulfillment status from that, not just the API response. If using RevenueCat, it picks up the new renewal date automatically; no RC-side action needed.

### 6.4 Android — Google Play billing deferral

- Endpoint: `purchases.subscriptions.defer` (Play Developer API v3, service-account auth) with `expectedExpiryTimeMillis` (current expiry — acts as an optimistic-concurrency check) and `desiredExpiryTimeMillis` (current + days).
- **Verify at implementation time** whether a `subscriptionsv2` deferral now exists; as of mid-2026 deferral still lives on the v1-style endpoint and remains supported. If Streeka bills through Play Billing Library 5+/subscriptionsv2 elsewhere, the defer call is still made against the legacy resource with the purchase token.
- On mismatch of `expectedExpiryTimeMillis` (renewal happened mid-flight), re-fetch and retry once.

### 6.5 Failure handling

- Store call fails → `fulfillments.status = failed`, credits revert to `banked`, retry with backoff on next worker run. Alert (however the backend alerts today) after 3 consecutive failures for one user.
- Never double-apply: check for an existing `pending` fulfillment per user before creating a new one; idempotency via `store_request_id`.

## 7. Conversion detection & fraud controls

### 7.1 Conversion signal

Hook the existing purchase-event pipeline (RevenueCat webhooks if present — `INITIAL_PURCHASE` with no trial, or `RENEWAL`/trial-conversion event; otherwise App Store Server Notifications V2 `SUBSCRIBED`/`DID_RENEW` + Play RTDN). Conversion = **first event where money was actually charged** for the referred user. Record the transaction id.

### 7.2 Fraud rules (all v1-mandatory, all cheap)

1. Can't redeem your own code (same user id).
2. Referred account must be **< 14 days old** at code entry.
3. One code redemption per account, ever. One credit per referred user, ever (unique constraint on `referrals.referred_user_id` enforces both).
4. Device check: if the referred user's device identifier (whatever install-id the app already generates) matches one previously associated with the referrer's account → attribute silently but **flag, don't credit** (`revoked`, reason `self_referral_suspected`).
5. Pay-on-conversion is the main defense — a fraudulent referral costs the attacker a real subscription payment to harvest one free month.
6. Fraud score per referrer: increment on clawbacks/flags; at ≥3, freeze crediting for that account and surface for manual review. No auto-bans.

## 8. Analytics (Mixpanel)

Fire these server-side where the state changes server-side; client-side only for UI interactions:

| Event | Properties |
|---|---|
| `referral_share_opened` (client) | source: settings \| onboarding_prompt |
| `referral_code_entered` (client) | result: valid \| invalid \| expired_window \| own_code |
| `referral_attributed` | code, referrer_id, campaign (e.g. `bowral_2026`) |
| `referral_converted` | days_to_convert, platform |
| `referral_credit_issued` | banked_total_days |
| `referral_extension_applied` | days, platform, credits_coalesced |
| `referral_credit_over_cap` | — |

Funnel to watch: share_opened → code_entered(valid) → converted → extension_applied. The pilot's success metric is **redemption rate** (do codes get used at all), not volume.

## 9. Notifications

- **Referrer, on attribution:** push — *"{Name} just started their Streeka trial with your code."* (nice-to-have, can ship after pilot)
- **Referrer, on extension applied:** push + email — *"Your mate subscribed — we've pushed your next bill back {n} days. New renewal: {date}."* **Required for launch**; the invisible-fulfillment design only works emotionally if the user is told.
- **Referred user, on valid code:** in-app confirmation only.
- Copy tone: match the existing voice guide (plain, mate-to-mate, no "unlock rewards!" growth-speak).

## 10. Edge cases

| Case | Behavior |
|---|---|
| Referrer churned when credit issued | Credit banks; applies if they resubscribe within 12 months (worker re-checks eligibility) |
| Referrer in own free trial | Credits bank; fulfill after their first paid period |
| Referred user refunds first charge | Revoke unapplied credit; if applied, absorb + fraud-score |
| Referrer changes plan/price | Extension is time-based, unaffected; use current subscription's transaction id at fulfillment time |
| Referrer switches platform (iOS→Android) | Credits are platform-agnostic; fulfill against whichever subscription is active at fulfillment time |
| Apple slot exhausted (2 used) | Bank; worker retries as the trailing-365-day window rolls |
| Referred user converts, then referrer's data deleted (account deletion) | Cascade-delete referral rows per existing deletion flow; credits die with the account |
| Two users enter each other's codes | Allowed — both were legitimately new at some point only if both accounts <14 days old; rule 7.2.2 handles it |

## 11. Rollout

1. **Feature flag** (`referral_program`, default off) gating: code generation/backfill, all UI entry points, attribution. Fulfillment worker ships enabled (it's a no-op with no credits).
2. **Pilot:** enable for the Bowral Classic cohort (however that cohort is identifiable — campaign attribution, event tag, or a manual allowlist). Pilot messaging: *"Training for Bowral with mates? You both get a month free."* Tag all pilot events `campaign: bowral_2026`.
3. Exit criteria to go GA: ≥N code redemptions (Sam to set N), ≥1 full fulfillment verified end-to-end in production on **both** platforms, zero billing-support tickets caused by extensions.
4. Kill switch: flag off stops new attribution/credits immediately; already-banked credits still fulfill (never claw back earned rewards for a product decision).

## 12. Assumptions to verify before coding (in priority order)

1. **RevenueCat or direct store integration?** This decides the conversion-webhook source (§7.1) and whether promotional entitlements are available for the referred-user trial extension (§13.1).
2. **How is the 2-week trial implemented?** Store-level intro offer vs. app-level entitlement. This determines the mechanism for the 4-week referred trial (§13.1).
3. Existing deep-link / deferred-deep-link infra (Branch, AppsFlyer, custom?) for share links.
4. Existing scheduled-job/worker infra for the fulfillment worker.
5. App Store Connect API key with In-App Purchase permission; Play service account with the Play Developer API enabled and the exact defer-endpoint status (§6.4).
6. Existing push/email infrastructure for §9.
7. Feature-flag system in use (Mixpanel flags are available if nothing else exists).
8. Whether any web/Stripe billing exists (assumed **no** — app-store billing only; if wrong, add a trivial Stripe path: credit → coupon/`billing_cycle_anchor` push).

## 13. Design notes / rationale (context for the agent, not tasks)

### 13.1 Referred-user trial extension — two valid mechanisms

- **If trial is app-level / RevenueCat-managed:** grant a promotional entitlement (or extend the entitlement expiry) for +14 days. Easiest.
- **If trial is a store intro offer:** the store trial stays at 2 weeks; layer app-level entitlement on top so the user experiences 4 free weeks (they'd hit the store's "trial ending" at week 2 — suppress confusion with clear copy, or move the trial fully app-side; implementer's call, flag the tradeoff in the PR).

### 13.2 Why extensions and not anything else

Offer codes: rejected — no Android equivalent, requires user redemption action. Cash: rejected — payout rails, fraud, tax, turns advocates into affiliates. Points: rejected — complexity with no v1 benefit. Renewal extension is the only mechanism that is cross-platform, server-side, and zero-user-action.

### 13.3 References

- Apple: App Store Server API → "Extend a Subscription Renewal Date" / "Extending the renewal date for auto-renewable subscriptions"
- Google: Play Developer API → `purchases.subscriptions.defer`
- Apple server notifications V2: `RENEWAL_EXTENDED`
