# Blog queue — @streeka.com

**Cadence:** two a week, Tuesday and Thursday, starting when armed.
**Gate:** the job drafts post + hero image and commits to a branch. Nothing reaches the live site
without Sam merging. Set 2026-08-22.
**Source of topics:** `keywords-ai-cycling-coach-2026-08-22.md` — the seven angles the site does
not already cover. Everything else in that export is already served by a `compare/` page.

At two a week these seven last three and a half weeks. **More seeds are needed before then** —
see the seed list at the bottom of the keyword brief. Pulling a fresh AnswerThePublic export is a
manual step Sam has to do; the tool has no API here.

| # | Status | Target keyword | Working title | Angle |
|---|---|---|---|---|
| 1 | **drafted 2026-08-22** | ai cycling coach ftp | Can an AI cycling coach work out your FTP without a test? | Yes, and the test was always the weak link. Same argument as carousel 1. |
| 2 | **drafted 2026-08-25** | best free ai cycling coach / ai cycling coach free | What you actually get from a free AI cycling coach | Where free stops working — honest, not a bait piece. PR: https://github.com/samsutherland/streeka-site/pull/2 |
| 3 | drafted 2026-08-27 | cycling coach ai cost / price | What does an AI cycling coach cost, really? | Against a human coach at $200–400/mo. Price is the barrier riders name, not independence. PR: https://github.com/samsutherland/streeka-site/pull/3 |
| 4 | drafted 2026-09-01 | chatgpt ai cycling coach / cycling coach ai prompt | Using ChatGPT as your cycling coach: what works, what breaks | Genuinely useful prompts, then the honest failure modes. High trust, high share. PR: https://github.com/samsutherland/streeka-site/pull/4 |
| 5 | drafted 2026-09-03 | ai cycling coach reddit | What cyclists on Reddit actually say about AI coaching | We already did this research — `VoiceOfTheCyclistReddit.md` §8. PR: https://github.com/samsutherland/streeka-site/pull/5 |
| 6 | queued | ai cycling coach review | AI cycling coach reviews: what to look for before you trust one | Review-of-reviews; sets the criteria the category should be judged on |
| 7 | queued | ai cycling coach app | Choosing an AI cycling coach app | Highest volume term in the set (10/mo) |

## House rules for these posts

- **Match the existing bar.** 1,600–2,400 words. The five live posts are genuinely good and a run
  of thin posts would drag them down, which is the whole risk of publishing at volume.
- **Voice:** dry, second person, short paragraphs, one idea per line, self-deprecating. Read
  `generic-cycling-training-plans.md` before writing.
- **Sell confidence, not AI.** See `.streeka/ConfidencePhilosophy.md`. The product does not lead.
- **Use the real research.** `VoiceOfTheCyclist.md` and `VoiceOfTheCyclistReddit.md` are full of
  actual rider language. Quoting a real rider beats inventing a persona.
- **Do not compete with our own pages.** If the intent is a competitor comparison, it belongs in
  `compare/`, not the blog.

---

## Loop status — 2026-08-22

**Post 1 is drafted and open as a PR:** https://github.com/samsutherland/streeka-site/pull/1
(branch `blog/ai-cycling-coach-ftp`). Nothing merged; the site is unchanged.

Proven end to end: topic → post → hero image → build check → branch → PR.

- Post written to `src/content/blog/can-an-ai-cycling-coach-work-out-your-ftp.md`, 1,500 words,
  matching the voice of the five live posts.
- Hero generated with **gpt-image-2 at 1536×1024** via
  `image-background-generator/scripts/generate_background.py:generate_still_openai` — the same
  function and size the existing heroes came from, so no new image tooling was needed.
- `npm run build` passes. Verified the post is in `dist/sitemap-0.xml`, listed on the blog index,
  and its own page renders. This is the check `streeka-site/AGENTS.md` asks for.

### What is still manual

1. **Arming the schedule.** Not done — same rule as the carousel machine: building it is separate
   from turning it on.
2. **Fresh keyword exports.** AnswerThePublic has no API here, so pulling new seeds is Sam's job.
   Ten candidate seeds are listed at the bottom of the keyword brief. Needed within about three
   weeks at two posts a week.
3. **After a merge:** `npm run seo:submit-sitemap`, then Search Console URL inspection for
   high-intent posts.

### Note for whoever wires the schedule

The writing step is not scriptable the way the reel pipeline is. A 1,600-word post that matches
the house voice and cites the real research needs an agent that has read the source docs, not a
template filler. So the scheduled job should be a Claude Code run against this queue file, not a
Python script — the Python is only needed for the hero image and the build check.

### Armed 2026-08-22

`com.streeka.blogdraft` is installed and loaded. **Tuesday and Thursday at 08:00 local, first
fire Tue 25 Aug.** Both calendar intervals confirmed registered with launchd.

It runs `ContentGenerator/.claude/skills/blog-draft/scripts/blog_draft.sh`, which drafts the top
`queued` row, generates the hero, checks the build, opens a PR and returns the repo to `main`.
It never merges.

Stop it with `touch ~/.streeka-blogdraft-STOP`.
