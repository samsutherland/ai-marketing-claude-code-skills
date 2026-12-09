# RevenueCat / Mixpanel Tracking Audit

**Date:** 2026-11-06  
**Scope:** Phase 2, Task 4 — read-only comparison of the Flutter implementation with `.streeka/tracking-requirements-2026-08-22.md`  
**Decision:** Implement the smallest app-only identity, subscription-profile, and schema-version gaps. Do not change purchases, entitlements, products, offerings, pricing, paywall placement, trial length, or paywall logic.

## Stable identity decision

The existing implementation has already made the identity choice the August contract left open: the stable Streeka user ID is the Entra `oid`, falling back to `sub`. `AuthTokenStore` stores it as `streekaUserId`; the backend uses it as `externalUserId`; Mixpanel receives it through `identify()`; RevenueCat receives it through configuration and `logIn()`.

This audit preserves that decision. It does not introduce email matching or a new identifier.

## Requirement matrix

| Requirement | Status before Phase 2 | Evidence | Smallest safe action |
|---|---|---|---|
| A1 — one cross-system ID | Partial | Stable Streeka ID is passed to Mixpanel and RevenueCat, but RevenueCat never receives `$mixpanelDistinctId` and Mixpanel profiles lack `revenuecat_app_user_id`. | Set RevenueCat's reserved Mixpanel ID at SDK initialisation and after login; set `revenuecat_app_user_id` on the Mixpanel profile when identity is established. |
| A2 — preserve anonymous-to-known identity | Implemented in app flow | `AnalyticsService.identify()` is called only after tokens establish the stable user ID. Pre-login events use Mixpanel's anonymous ID. | Preserve timing; make identity ordering awaitable so the RevenueCat join uses the post-identify distinct ID. |
| A3 — non-anonymous RevenueCat ID after login | Implemented | Both native auth paths call `RevenueCatService.login(streekaUserId)`; startup config uses the same ID for returning users. | Preserve behaviour and purchase migration. Add tests around the new join attributes only. |
| A4 — subscription state in Mixpanel | Absent | RevenueCat caches `CustomerInfo`, but no callback mirrors entitlement state to Mixpanel People. | Map `CustomerInfo` to `free`, `trial`, `paid`, or `churned`, with RevenueCat-derived lifecycle timestamps, and update on every customer-info change. |
| A5 — acquisition source | Absent | No AdAttributionKit binding or profile property exists. | Defer. The contract explicitly budgets the native/platform-channel work separately. |
| C1 — one metric, one owner | Partial documentation | The source-of-truth matrix exists in the tracking contract, not in canonical `marketing-os/measurement.md`. | Do not edit `marketing-os/` under the contract's approval boundary. Record as an outstanding documentation gate. |
| C2 — RevenueCat owns purchases | Implemented in app | Mixpanel initialises with `trackAutomaticEvents: false`; no new `$ae_iap` is emitted by the Flutter SDK. | Preserve. Lexicon state remains a production-console check. |
| C3 — global tracking schema version | Partial | New onboarding events carry `schema_version: 1`; other events do not, and the required property name is `tracking_schema_version`. | Inject `tracking_schema_version: 2` into every event while retaining the legacy onboarding property for the comparison window. |
| C4 — app version and build | SDK-provided, not contract-verified | Mixpanel supplies `$app_version_string` and `$app_build_number`; the app does not add the exact schema aliases. | Defer explicit aliases; verify in live data after release. |
| C5 — background/offline delivery | Partial | Mixpanel provides native queueing; no app lifecycle flush was found. | Defer to an airplane-mode/lifecycle test rather than changing lifecycle behaviour in the identity patch. |
| C6 — curated Lexicon | Not verifiable in repository | Lexicon is Mixpanel project configuration. | Separate production-console task and approval. |
| C7 — tracking change record | Not yet complete | No release entry exists because this change has not shipped. | Add the dated canonical measurement note only when a release is approved and its version is known. |

## Approved implementation slices

1. Add the global `tracking_schema_version: 2` property and focused analytics tests.
2. Complete the reciprocal identity join without changing authentication or purchase behaviour.
3. Mirror RevenueCat entitlement state onto Mixpanel People and test all four states.
4. Run focused Flutter tests, the relevant wider test suite, formatting, and `flutter analyze`.

## Release and live-validation gates

These cannot pass from an unmerged local change:

- Ten sampled RevenueCat customers resolve to the intended Mixpanel profiles without email.
- Mixpanel can segment behavioural events by `subscription_status` from the released build.
- RevenueCat new customers and Mixpanel installs reconcile within 10% over a 30-day window.
- Mixpanel Lexicon verification/hiding/dropping work is complete.

No merge or release is authorised by this audit.

## Local implementation outcome — 2026-11-08

All four approved app-only slices are implemented in the local `streaka` worktree:

- Every emitted event receives locked `tracking_schema_version: 2`; the existing onboarding `schema_version: 1` remains for comparison.
- Mixpanel identification is awaited before RevenueCat receives the resulting distinct ID. Mixpanel People also receives the reciprocal `revenuecat_app_user_id`.
- If Mixpanel identification fails, the join stops rather than attaching RevenueCat to a previous user's Mixpanel profile.
- RevenueCat `CustomerInfo` changes mirror `free`, `trial`, `paid`, or `churned` to Mixpanel People. Lifecycle timestamps are RevenueCat-derived and use set-once semantics.
- Startup, native OTP/password/browser authentication, and the welcome flow all use the same ordering.

Verification completed locally: 70 focused and wider auth/onboarding Flutter tests pass. Repository-wide `flutter analyze` found no errors in the changed code, but still exits non-zero because of 210 pre-existing warning/info findings, including the unresolved `flutter_lints` include.

The release and live-validation gates above remain open. No merge, release, production-console mutation, pricing/offering/paywall change, or PII export was performed.
