# Spec: SAMI notes on Strava rides

**For:** a coding agent working in the Streeka app (Flutter) and Streeka API (.NET Azure Functions)
**Owner:** Sam · **Written:** 2026-11-18
**Status:** Draft. Gate 0 below must clear before any build work starts.

## Goal

When a rider finishes a ride, Streeka writes a short coaching note onto the same ride in Strava,
so the rider and their followers see what the ride did for the rider's goal.

This is a marketing feature. Riders already show their training to friends on Strava. If the note
says something specific and true about their plan, it shows what Streeka does without being an ad.

It combines three ideas:

1. **Ride name.** Rename "Morning Ride" to what the session was for.
2. **SAMI's verdict.** One line on what this ride meant for the goal.
3. **Why the plan changed.** A second line, only when the plan changed around this ride.

### Example: planned session, done as planned

> **Sweet spot 3×12 · building for Bowral**
>
> ✅ Sweet spot session done. 9 weeks to Bowral — on track.
> Coached by SAMI · streeka.com/strava

### Example: session cut short, plan adjusted

> **Threshold 4×8 · building for Bowral**
>
> Shortened to 60 min after a heavy week. 9 weeks to Bowral.
> Tomorrow's now an easy spin — that's the plan adjusting, not falling apart.
> Coached by SAMI · streeka.com/strava

### Example: ride outside the plan

> *(name left as it was)*
>
> Bonus ride outside the plan. 9 weeks to Bowral.
> Coached by SAMI · streeka.com/strava

## Gate 0: Strava permission (Sam, before any build)

Strava tightened its API terms in November 2024 and again in mid-2026. As reported, the terms
ban using Strava API data in AI, including prompts and derived data, and limit how long Strava
data can be cached. None of the sources address writing to an activity.

This design never puts Strava data into SAMI or any model. The note is generated only from
Garmin/Wahoo data that Streeka already has. Strava is used only to find the matching activity
and write text to it. That is our reading, though, not Strava's. Before building:

- [ ] Get written confirmation from Strava that this pattern is allowed: AI-generated text from
      non-Strava data, written to the user's own activity through `activity:write`, with Strava
      data used only to match activities.
- [x] ~~Register the Strava app and get it reviewed.~~ **Already done.** Streeka's existing Strava
      API app (checked 2026-11-18): Standard Tier, category SocialMotivation, linked to the
      Streeka club, **999 athletes allowed**, 6 connected. Limits: 600 requests / 15 min and 6,000
      a day overall; reads are capped at 300 / 15 min and 3,000 a day. Use this app. Don't
      register a new one.
- [ ] Find out what the 6 connected athletes are connected for, and which scopes they granted.
      They'll need to re-authorise with `activity:write`.
- [ ] Read Strava's current brand guidelines. The connect button and the attribution have to
      follow them.

If Strava says no or doesn't answer, stop. Don't build around it.

**Rate-limit budget:** each ride costs about 3 calls: 1 read to match it, 1 write, and sometimes
1 read + 1 write for the line 2 update. 3,000 reads a day covers well over 1,000 rides a day, far
beyond what's needed in the first months. The 999-athlete cap matters sooner: raise it with
Strava before connected riders pass about 800.

## How it works

### 1. Connect Strava

- Add Strava as a provider behind the existing `IExternalAuthProvider` pattern, next to Garmin
  and Wahoo. It is **write-only in purpose**: Strava is not a data source for Streeka.
- Request the scopes `activity:write` and `activity:read`. `activity:read` is needed to receive
  webhooks and read an activity's start time for matching. Do not request `activity:read_all`.
  Rides set to "Only Me" are private and aren't worth notes for marketing.
- Riders can connect Strava only after they have connected Garmin or Wahoo. Without one of those
  there is nothing to write from.
- Put the entry point on the Manage Connections screen, using Strava's own "Connect with Strava"
  button.

### 2. Find the matching Strava ride

The same ride arrives twice: from Garmin/Wahoo into Streeka, and from the device into Strava.
Either one can arrive first.

- Subscribe to Strava's webhook for `activity` + `create` events.
- When an event arrives, fetch that activity's `start_date` and `elapsed_time` only.
- Match it to a Streeka activity for the same user if:
  - start times are within **±2 minutes**, and
  - elapsed times are within **±5%**.
- If there's no match yet, queue a retry: every 15 minutes for 6 hours, then give up silently.
- If more than one Streeka activity matches, do nothing for that ride.
- **Strava data kept:** the Strava athlete ID, tokens, and for each ride the Strava activity ID,
  the match result and the text we wrote. Delete start time and elapsed time once matching
  finishes, and in any case within 7 days. **Never pass any Strava field to Azure OpenAI or SAMI.**

### 3. Write the ride name (idea 1)

- Format: `{session name} · building for {goal short name}`. Keep it to 60 characters or fewer.
  If that's too long, drop the "· building for…" part.
- **Only rename if the ride matched a planned session.** Unplanned rides keep their name.
- **Only overwrite a default name.** Rename only if the current Strava name still looks like an
  auto-generated one ("Morning Ride", "Afternoon Ride", "Evening Ride", "Night Ride", "Lunch Ride",
  Garmin's "{Place} Cycling" / "{Place} Road Cycling", Wahoo's defaults). Collect the real
  patterns from test accounts before launch. **If unsure, don't rename.** A rider who named their
  ride "Brutal headwind 😤" must never lose that.

### 4. Write the description (ideas 2 and 3)

The description is up to three lines, put **above** whatever the rider already wrote. Never
delete or edit the rider's own text.

**Line 1: SAMI's verdict.** Always present when we write anything.

| Ride type | Template shape |
|---|---|
| Planned session, done roughly as planned | `✅ {session type} done. {countdown}{on-track}` |
| Planned session, shorter or easier | `Shortened to {duration}{reason}. {countdown}` |
| Planned session, longer or harder | `Went longer than planned today. {countdown}` |
| Different session from the one planned | `Swapped for {what they did}. {countdown}` |
| Ride with no planned session | `Bonus ride outside the plan. {countdown}` |

- `{countdown}` = "N weeks to {goal short name}" (or "N days" inside 3 weeks). Leave it out if
  there's no dated goal event.
- `{on-track}` = " — on track." Use it **only** when (a) the goal event is still scheduled and
  (b) the rider completed at least 75% of planned sessions in the last 14 days. Otherwise drop
  it. Sam to approve this threshold (see Open questions).
- "Done roughly as planned" = duration within ±15% and the session's main intensity target hit.
  Reuse whatever the planner already uses to mark a session completed. Don't create a second
  definition.
- An LLM can polish the wording, but the template decides **what is said**. Check the output
  before writing it: 120 characters or fewer, no figures that aren't in the template inputs, and
  nothing from the "Never say" list. If the check fails, use the plain template text.

**Line 2: why the plan changed.** Only when there is a recorded plan adjustment linked to this
ride: SAMI changed an upcoming session because of it.

- Shape: `{what changed next}{short reason} — that's the plan adjusting, not falling apart.`
  Vary the ending: write 4–5 approved closers and rotate them, so feeds don't show the same
  sentence every day.
- **The reason must come from SAMI's stored reason for the adjustment.** Never infer one by
  connecting two facts ("short ride + high RPE, so tired"). If no reason is stored, write what
  changed and nothing else: "Tomorrow's now an easy spin."
- **Public-safe reasons only.** Map the stored reason to a training word: heavy week, fatigue,
  time, schedule, recovery. Never repeat the rider's private notes, mood, RPE, illness, injury,
  work or family details. Those are shared with SAMI, not with their followers. If the reason
  doesn't map to a safe word, leave it out.
- 160 characters or fewer, with the same output check as line 1.

**Line 3: footer.** `Coached by SAMI · streeka.com/strava`

- `streeka.com/strava` is a new redirect to the homepage (or a dedicated page later) that adds
  `utm_source=strava&utm_medium=ride_note`. Build it on the website as part of this work.
- Don't say "AI-powered", "AI coach" or similar in the footer.

### Never say (public text)

Voice coach, talk to SAMI, crushed it, beast mode, optimise, elite, "AI-powered". Also never
include weight, FTP, health data, TSS/CTL/ATL or any other jargon, or a claim the data doesn't
support. Use Streeka and SAMI exactly as written.

### 5. When to write, and rewriting

- Write once, after matching. If the plan adjustment for that ride lands later (for example the
  rider gives feedback that evening and SAMI adjusts), update line 2 **once**, within 24 hours of
  the ride.
- Before any update, re-read the Strava description and only replace our block if it is still
  exactly the text we wrote. If the rider edited it, leave it alone for good.
- Nothing is written to rides older than 48 hours at the time they're matched, including
  backfilled rides on first connect.
- If SAMI has nothing specific to say (no plan, no goal, no match), **write nothing**. No
  generic note is better than a weak one on someone's public ride.

## Rider controls (app)

On the Strava connection screen:

- **Main toggle:** "Add SAMI's notes to my Strava rides". Off until the rider turns it on.
- **Sub-toggles** (on once the main toggle is on):
  - "Rename rides to the session"
  - "Show my goal event name". When off, the countdown becomes "N weeks to race day" and the name
    drops "· building for…".
- **Preview:** show the note that would have been written for the rider's most recent ride,
  before they turn it on.
- **Per ride:** on the activity detail screen, if we wrote to Strava, show "On Strava ✓" and a
  "Remove from Strava" action. Remove restores the original name and takes our block out of the
  description, unless the rider has changed it since, in which case leave it.
- Turning the main toggle off stops new writes. It doesn't change rides already written.

## Tracking (Mixpanel)

| Event | Properties |
|---|---|
| `strava_connected` / `strava_disconnected` | — |
| `strava_notes_setting_changed` | `setting`, `value` |
| `strava_note_written` | `ride_type`, `renamed` (bool), `has_plan_change_line` (bool), `used_fallback_text` (bool) |
| `strava_note_skipped` | `reason`: `no_match`, `multiple_matches`, `no_plan_or_goal`, `user_named_ride`, `too_old`, `check_failed` |
| `strava_note_removed` | `ride_type` |

On the website side, the `streeka.com/strava` redirect carries UTMs, so trials can be traced in
the existing attribution setup.

## Rollout

1. **Sam only.** Turn it on for Sam's account alone (feature flag) and run it on Sam's own rides for
   2 weeks. Sam reads every note.
2. **Up to 10 riders.** Pick riders from the Bowral cohort who use Strava. Sam reads every note
   for the first week.
3. **Everyone.** Still opt-in. Strava's app limits don't block any stage; only the feature flag
   and Gate 0 do.

## Measure

- **Main metric:** trial starts from `utm_source=strava`.
- **Health checks:** opt-in rate among riders with Strava connected; `strava_note_removed` per
  note written; riders turning the toggle off. If more than 1 in 20 notes gets removed, or
  turn-offs rise, pause and read the notes before going wider.
- Decide after 4 weeks at stage 3: keep, change the wording, or kill.

## Do not change / out of scope

- Do not use Strava as a source of activities, metrics or anything SAMI reads.
- Don't write to Strava for riders who don't have Garmin or Wahoo connected.
- No referral link in the footer yet. That depends on the referral program and is a later change.
- No images, maps or photos on the Strava activity.
- Don't change existing Garmin/Wahoo sync, plan generation or feedback flows. Only read from them.

If any of these need to change, stop and ask Sam.

## Open questions (Sam)

1. Is "on track" = at least 75% of planned sessions in 14 days with the goal still scheduled the
   right bar? It's a public claim, so it should be strict.
2. Does the API store a **reason** when SAMI adjusts the plan, linked to the ride that caused it?
   If not, line 2 can only say what changed, not why, until that's added.
3. Should the footer link go to the homepage or to a short "what SAMI does with your rides" page?
4. Approving the public note wording counts as a customer-facing claim. Sign off the templates
   and closers before stage 2.

## Done when

1. Gate 0 is cleared and recorded here, with Strava's written reply linked.
2. Tests cover: the match window (inside/outside ±2 min and ±5%), multiple matches → skip,
   default-name detection (renames "Morning Ride", leaves "Brutal headwind 😤"), the rider's
   existing description is kept below ours, rewrite skipped once the rider has edited, nothing
   older than 48h, nothing written with the toggle off, and no Strava field in any Azure OpenAI
   request.
3. On Sam's account, a real Garmin ride and a real Wahoo ride each get a correct name and note
   within 30 minutes of the ride arriving in Strava. "Remove from Strava" restores both.
4. The PR lists every Strava field read and stored, and when each is deleted.

## Sources (Strava rules, checked 2026-11-18)

- Strava rate limits and athlete capacity: https://developers.strava.com/docs/rate-limits/
- Strava API FAQ (self-upgrade to 10 athletes, review past 10): https://communityhub.strava.com/developers-knowledge-base-14/strava-api-faq-12906
- Review wait times (developer forum): https://communityhub.strava.com/developers-api-7/everyone-waiting-on-athlete-limit-increase-let-s-coordinate-13265
- 2026 API tightening (secondary report): https://www.techrepublic.com/article/news-strava-api-scraping-crackdown/
- AI use and caching limits (secondary, Terra): https://tryterra.co/blog/strava-api-changes-2026
- 2024 agreement change: https://dcrainmaker.com/2024/11/stravas-changes-to-kill-off-apps.html
