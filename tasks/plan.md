# Implementation Plan: Restore Streeka Operations Foundations

**Status:** Phase 1 complete. Phase 2 implementation is merged in Streeka 1.2.7+33 and awaiting App Store and Google Play release; post-release validation remains open.  
**Prepared:** 2026-11-05  
**Scope:** Fix the four immediate priorities identified during the MarketingBrain review. This plan authorises no publishing, deployment, spend, outbound communication, or production-data change.

## Overview

Restore the existing automation to a trustworthy baseline before adding an autonomous operating layer. The work first repairs the empty carousel supply and broken blog-PR check, then makes operational health distinguish a successful process from a healthy business outcome, verifies and completes the RevenueCat/Mixpanel measurement join, and finally gives the weekly Streeka AI Market Brief a structured handoff into MarketingBrain.

## Evidence Behind the Plan

- The carousel queue has `0` ready entries. The scheduled builder has failed repeatedly since 2026-09-27 with `Failed to authenticate: OAuth session expired and could not be refreshed`.
- The daily status is `result: ok` even though the carousel slot has no supply. Execution health and readiness are currently conflated.
- The blog-PR check fails because `gh` resolves the stale x86_64 `/usr/local/bin/git`; the working native Git is `/opt/homebrew/bin/git`.
- The Flutter app now aligns RevenueCat and Mixpanel around a stable Streeka user ID, but the August contract is only partly implemented: no `$mixpanelDistinctId` RevenueCat attribute, no reciprocal `revenuecat_app_user_id` Mixpanel property, no subscription-state mirror, and the new events use `schema_version` rather than the specified global `tracking_schema_version`.
- The weekly Market Brief produces useful research, but it has no structured, deduplicated handoff into MarketingBrain and can generate recommendations faster than they can be acted on.

## Architecture Decisions

- Repair existing ContentGenerator jobs; do not build replacement automation.
- Separate **execution status** (`job ran`) from **operational readiness** (`queue has cover`, checks are trustworthy).
- Keep the carousel builder unable to publish. Recovery ends with verified local assets and queue entries.
- Treat RevenueCat as the source of truth for trials, paid conversion, churn, and revenue; use Mixpanel for product behaviour and joined segmentation.
- Implement the Market Brief handoff as structured findings first. Do not automate actions from research during this phase.
- Keep every external or production action behind the approval boundaries in `AGENTS.md`.

## Dependency Graph

```text
Carousel credentials/trust recovery ──> queue refill ──> readiness verification

Native Git resolution ──> reliable PR check ────────┐
Queue/build alarm inspection ────────────────────────┼─> truthful health status
                                                     │
Tracking implementation audit ──> identity join ──> subscription mirror ──> live reconciliation

Market Brief schema ──> sample structured intake ──> approval of later automation
```

## Task List

### Phase 1: Restore current operations

- [x] Task 1: Recover the carousel builder and refill the queue
- [x] Task 2: Fix the blog pull-request health check
- [x] Task 3: Report degraded readiness explicitly

### Checkpoint: Existing machines are trustworthy

- [x] Carousel queue contains at least six verified, unpublished entries.
- [x] A publish dry run can read the next entry without publishing it.
- [x] Blog PR status resolves successfully under the same environment used by the scheduled job.
- [x] Empty supply or a failed dependency produces a degraded/attention-required status even when housekeeping itself ran.
- [x] Sam reviewed the evidence and approved Phase 2.

### Phase 1 verification evidence — 2026-11-06

- Renewed the existing Claude session, accepted the explicitly approved workspace trust, and reconnected the existing Canva connector. `claude mcp list` reports `claude.ai Canva` connected.
- Ran the existing non-publishing carousel builder. Its log ends with `queue: 0 -> 6 ready`, `verify: 6 queued, all with 8 slides and a caption`, and `=== carousel build done ===`.
- Independently inspected all six queue entries: each has eight PNG slides, a caption, a Canva design ID, and `posted_at: null`. Both carousel build and publish alarms are clear.
- Pinned the carousel publisher wrapper to the established `/usr/local/bin/python3` runtime so manual verification and launchd use the same installed publishing dependencies.
- Re-ran `carousel_publish.sh --dry-run`: it selected `Check it twice`, reported `[DRY RUN] no upload, no publish, queue untouched`, and left all six entries ready.
- The blog PR check now resolves native Git without changing the machine-wide Git installation.
- A live status refresh reports `Operational readiness: HEALTHY`; ten focused readiness/status tests pass, shell syntax validation passes, and `git diff --check` passes for the touched files.
- Observed the next normal 20:00 autopost slot without triggering it manually: token checks reported `2 ok`, readiness remained healthy, the slot completed successfully, execution status returned to `ok`, and the autopost alarm is clear.
- No content was manually published during recovery.

### Phase 2: Establish reliable business measurement

- [x] Task 4: Audit the live RevenueCat/Mixpanel implementation against the existing contract
- [x] Task 5: Close the approved identity and subscription-state gaps in app code

### Checkpoint: Funnel evidence is joinable

- [x] The implementation was reviewed and merged in Streeka PR #270.
- [ ] Streeka 1.2.7+33 is released by the App Store and Google Play.
- [ ] Ten sampled RevenueCat customers resolve to the intended Mixpanel profiles without email matching.
- [ ] Subscription status can segment Mixpanel funnels.
- [ ] RevenueCat new customers and Mixpanel first opens have a documented, version-filtered reconciliation result using like-for-like definitions.
- [ ] Existing purchases, entitlements, pricing, offerings, paywall logic, and trial length are unchanged.
- [ ] Sam reviews the reconciliation before the numbers feed an autonomous recommendation.

### Phase 3: Give the Market Brief a bounded handoff

- [ ] Task 6: Define and pilot the structured Market Brief intake

### Checkpoint: Intelligence produces decisions, not backlog

- [ ] The latest brief can be represented as deduplicated finding records.
- [ ] Each finding links to an existing priority, campaign, assumption, or explicit new risk.
- [ ] The pilot yields at most one recommended action and one monitor item; everything else is deferred or dismissed with reasons.
- [ ] No finding triggers publishing, spend, outreach, deployment, or repository state changes automatically.

## Approval Boundaries

Approval of this plan would permit implementation and local verification of Tasks 1–6. It would **not** permit:

- Publishing or scheduling customer-facing content
- Merging or deploying product changes
- Changing RevenueCat products, offerings, entitlements, pricing, or trial rules
- Sending email, support messages, DMs, or notifications
- Starting paid spend
- Changing public positioning
- Feeding athlete-level health or conversation data into MarketingBrain

Each such action requires its own explicit approval immediately before execution.

## Risks and Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Headless Claude credentials expire again | Carousel supply silently stops | Surface credential failure as degraded readiness; add a periodic non-mutating authentication preflight. |
| Repairing the queue accidentally publishes | Public content changes without approval | Builder remains asset-and-queue only; verify all new entries have `posted_at: null`; use publisher dry run only. |
| Fixing Git by changing the whole machine | Other developer tools break | Change the scheduled job's explicit PATH or executable resolution; do not delete or replace system-wide Git during this work. |
| Identity changes disturb subscriber access | Paying users lose entitlement | Audit first, preserve stable user ID and transfer behaviour, add tests, and ship through the normal reviewed app release path. |
| Tracking changes manufacture an apparent improvement | Bad business decision | Preserve old events through the comparison window, stamp schema versions, and judge absolute RevenueCat trial starts first. |
| Market research creates a fresh backlog | Founder attention is consumed | One-action budget, deduplication, expiry dates, and explicit defer/dismiss outcomes. |

## Open Questions for Approval

1. Approve all three phases, or approve only Phase 1 first?
2. For Task 5, should implementation stop at a reviewed PR, with merge and release handled separately? Recommended: yes.
3. Should the Market Brief's first structured intake be stored under `marketing-os/intelligence/`? Recommended: yes.

## Definition of Complete

The immediate-priority work is complete when current automation is healthy and truthfully monitored, business funnel records are joinable across RevenueCat and Mixpanel, and one weekly Market Brief can enter MarketingBrain as structured evidence without creating an unbounded backlog or taking external action.
