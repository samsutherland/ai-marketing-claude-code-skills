# Immediate Priorities — Approval-Gated Task List

**Status:** Phase 1 verified. Phase 2 app implementation was reviewed and merged in Streeka PR #270, is included in version 1.2.7+33, and is awaiting App Store and Google Play release. Post-release live-data checks remain gated.

## Task 1: Recover the carousel builder and refill the queue

**Status:** Complete 2026-11-06.

**Progress:** After explicit approval, workspace trust was accepted and the existing Canva connector was reauthenticated. The existing builder refilled the queue from 0 to 6, verified every export, and cleared the build alarm. The publisher wrapper was pinned to the established Python runtime after the dry run exposed an interactive-shell interpreter mismatch. The repeated dry run succeeded and left the queue untouched. The next normal autopost slot passed token checks, reported healthy readiness, completed successfully, and cleared the stale execution failure. Nothing was manually published as part of recovery.

**Description:** Restore the existing Sunday carousel build job by resolving its expired headless-Claude authentication and workspace trust prerequisites, then run the non-publishing builder to refill the empty queue.

**Acceptance criteria:**
- [x] The scheduled-job environment can authenticate to the required model and Canva tools without an interactive prompt.
- [x] The builder grows the queue from 0 to at least 6 ready entries and exits successfully.
- [x] Every ready entry has eight exported slides, a non-empty caption, and `posted_at: null`.

**Verification:**
- [x] Inspect `~/.streeka-carouselbuild.log`: the latest run ends with `verify: 6 queued` or greater and no OAuth failure.
- [x] Run `scripts/carousel_publish.sh --dry-run`; confirm it selects the next item and publishes nothing.
- [x] Confirm the queue JSON remains valid and the carousel build alarm is cleared.

**Dependencies:** None  
**Files likely touched:** ContentGenerator carousel authentication/run configuration; possibly its launchd environment. No MarketingBrain content or public account state should change.  
**Estimated scope:** Medium

## Task 2: Fix the blog pull-request health check

**Status:** Complete 2026-11-06.

**Description:** Make the scheduled health check use the native `/opt/homebrew/bin/git` rather than the stale x86_64 `/usr/local/bin/git`, using a narrowly scoped PATH or executable-resolution change.

**Acceptance criteria:**
- [x] `gh pr list` completes under a launchd-equivalent environment.
- [x] `pending.py --print` returns an actual PR list or “nothing waiting,” not `check_failed`.
- [x] No global Git installation is deleted or replaced.

**Verification:**
- [x] Run the check with the scheduled PATH and confirm `git --version` resolves through `/opt/homebrew/bin/git`.
- [x] Run `python3 .claude/skills/autopost/scripts/pending.py --print`.
- [x] Confirm the next status refresh contains no Git architecture error.

**Dependencies:** None  
**Files likely touched:** ContentGenerator launchd job environment and/or `.claude/skills/autopost/scripts/pending.py`; focused tests if present or added.  
**Estimated scope:** Small

## Task 3: Report degraded readiness explicitly

**Status:** Complete 2026-11-06.

**Description:** Preserve the existing job result while adding a separate readiness state that becomes degraded when a required queue is empty, a build alarm exists, or a dependency check fails.

**Acceptance criteria:**
- [x] Status distinguishes the existing execution result from `readiness: degraded`.
- [x] Empty carousel supply includes ready count, estimated cover, build alarm state, and last builder failure.
- [x] A resolved condition automatically returns readiness to healthy without manual file editing.

**Verification:**
- [x] Ten focused tests cover healthy queue, low queue, empty queue, malformed queue, builder alarm, failed PR check, cleared condition, and status preservation.
- [x] `pending.py --print` remains non-mutating.
- [x] A live status refresh reports the real current state without publishing or building.

**Dependencies:** Tasks 1 and 2 provide the healthy reference state.  
**Files likely touched:** `.claude/skills/autopost/scripts/pending.py`, status/notification tests, and minimal documentation.  
**Estimated scope:** Medium

## Checkpoint: Existing machines are trustworthy

- [x] Tasks 1–3 acceptance criteria pass.
- [x] No content was manually published as part of recovery.
- [x] No unrelated MarketingBrain or ContentGenerator changes were modified.
- [x] Sam approved continuing to Phase 2.

## Task 4: Audit RevenueCat/Mixpanel implementation against the contract

**Status:** Complete 2026-11-06. Audit recorded in `tasks/revenuecat-mixpanel-audit-2026-11-06.md`.

**Description:** Produce a read-only gap matrix comparing the current Flutter implementation and live configuration with `.streeka/tracking-requirements-2026-08-22.md`. Confirm what shipped, what differs intentionally, and what remains absent before editing product code.

**Acceptance criteria:**
- [x] Every requirement A1–A5 and C1–C7 is marked implemented, partial, absent, or superseded with code/config evidence.
- [x] Stable user ID, anonymous-to-known merge, purchase migration, and subscription-state behaviour are explicitly verified.
- [x] The audit proposes the smallest safe change set and names any production configuration requiring separate approval.

**Verification:**
- [x] Review code in `streaka/lib/services/analytics_service.dart`, `revenue_cat_service.dart`, authentication call sites, and relevant tests.
- [ ] Compare live RevenueCat and Mixpanel records using aggregate or sampled identifiers without copying PII into MarketingBrain. This requires the released build and remains a Phase 2 checkpoint gate.
- [x] Sam approved proceeding with Phase 2 on 2026-11-06; the implementation was later reviewed and merged in PR #270.

**Dependencies:** Phase 1 checkpoint  
**Files likely touched:** Audit record under `MarketingBrain/tasks/`; no product files in this task.  
**Estimated scope:** Small

## Task 5: Close approved identity and subscription-state gaps

**Status:** App implementation reviewed and merged in PR #270. Version 1.2.7+33 is awaiting App Store and Google Play release; live validation remains open.

**Description:** Implement only the gaps approved after Task 4, expected to include the reserved RevenueCat-to-Mixpanel ID, reciprocal Mixpanel RevenueCat ID, subscription-state mirroring, and consistent global schema-version metadata.

**Acceptance criteria:**
- [ ] Ten sampled RevenueCat customers join to the intended Mixpanel profiles without email matching.
- [x] App code mirrors current `subscription_status` and RevenueCat-derived lifecycle timestamps; released-profile verification remains below.
- [x] Tracking events carry `tracking_schema_version: 2` while the legacy onboarding `schema_version` remains available.

**Verification:**
- [x] 70 focused and wider auth/onboarding Flutter tests pass, including new RevenueCat identity/subscription tests.
- [x] `flutter analyze` reports no errors in the changed code. The repository-wide command still exits non-zero on its existing 210 warnings/info findings, led by the unresolved `flutter_lints` include.
- [x] PR #270 was reviewed and merged, documenting the implementation and preserving pricing, offerings, entitlements, trials, paywalls, and purchase behaviour.

**Dependencies:** Task 4 and explicit approval of its change set  
**Files likely touched:** `streaka/lib/services/analytics_service.dart`, `revenue_cat_service.dart`, authentication/bootstrap call sites, and focused tests.  
**Estimated scope:** Medium

## Checkpoint: Funnel evidence is joinable

- [x] Phase 2 app changes are merged in version 1.2.7+33.
- [x] Version 1.2.7+33 is released by the App Store and Google Play. (Sam, 2026-11-24)
- [ ] Identity sample passes 10/10. (6/6 on 1.2.7 as of 2026-11-24)
- [x] Subscription segmentation works in Mixpanel. (`subscription_status` on profiles, 2026-11-24)
- [ ] A version-filtered reconciliation query and like-for-like definitions are recorded.
- [ ] An early post-release check is recorded, followed by a 30-day reconciliation result.

**Implemented safeguards:** Mixpanel identification is awaited before the RevenueCat join; a failed identification returns no distinct ID and cannot attach the prior profile; lifecycle timestamps use set-once semantics; RevenueCat remains the subscription source of truth; no products, offerings, pricing, entitlements, trials, paywalls, or purchase behaviour changed.

**Deferred edge case:** A same-device test that switched between two Streeka accounts still attached events to the previous Mixpanel profile. This is non-blocking for 1.2.7 because normal use is assumed to be one account per device, but it is not fixed and must not be described as fixed.

## Task 6: Define and pilot the structured Market Brief intake

**Description:** Add a small schema and documented workflow that converts the weekly Streeka AI Market Brief into evidence records consumed by the existing Marketing Chief of Staff. Pilot it manually with the 2 November brief before scheduling anything.

**Acceptance criteria:**
- [ ] Each finding records source, date, evidence, affected assumption, relevance, urgency, expiry, confidence, proposed test, and link to an existing priority/campaign or explicit new risk.
- [ ] Duplicate findings are detected by source and affected assumption.
- [ ] The pilot produces at most one recommended action and one monitor item; remaining findings are deferred or dismissed with reasons.

**Verification:**
- [ ] Validate a structured representation of the latest brief against the schema.
- [ ] Run a manual Chief-of-Staff review using current `context.md`, `state.md`, `learnings.md`, `measurement.md`, and the structured findings.
- [ ] Confirm the result takes no external action and mutates no active campaign without approval.

**Dependencies:** Task 4; Task 5 is required before product conversion rates are treated as reliable.  
**Files likely touched:** `marketing-os/intelligence/schema.json`, `marketing-os/intelligence/README.md`, one dated sample intake, and Chief-of-Staff instructions.  
**Estimated scope:** Medium

## Checkpoint: Ready for the next autonomy decision

- [ ] All task acceptance criteria pass.
- [ ] Every material action is traceable from evidence to approval to verification.
- [ ] No external-action approval boundary was crossed.
- [ ] Sam decides whether to automate the weekly intake or keep it manual for another cycle.
