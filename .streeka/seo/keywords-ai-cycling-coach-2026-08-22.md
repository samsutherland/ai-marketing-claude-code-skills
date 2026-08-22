# Keyword brief — "ai cycling coach" (AnswerThePublic, en-au, 2026-08-22)

**Source:** `.streeka/all_categories-ai_cycling_coach-en-au-22-08-2026.csv`
**Seed:** one — "ai cycling coach". 34 rows, 30 unique after duplicates.
**Site:** `~/git/streeka-site` (Astro; posts in `src/content/blog/`, 5 published)

---

## What the export actually contains

Only four rows carry any search volume at all, and they are the same idea twice:

| Vol | Keyword |
|---:|---|
| 10 | ai cycling coach app |
| 10 | best ai cycling coach *(three duplicate rows)* |

Everything else reads 0. That is not automatically fatal — these are long-tail, high-intent terms
and 0 in a tool often means "below the reporting floor", not "nobody searches this" — but it does
mean **this export cannot be treated as 34 post ideas.** It is one seed term, expanded
alphabetically, and a good chunk of it is already covered or unusable.

## Coverage audit against the live site

The site already ranks pages at most of this intent. Writing posts against these would compete
with our own pages rather than add anything.

| Keyword cluster | Status |
|---|---|
| cycling coach ai vs trainerroad ×3 | **Covered** — `compare/streeka-vs-trainerroad`, `compare/streeka-vs-cycling-coach-ai` |
| spoked ai cycling coach | **Covered** — `compare/streeka-vs-spoked`, `spoked.astro` |
| join ai cycling coach | **Covered** — `compare/streeka-vs-join` |
| claude ai cycling coach | **Covered** — `compare/streeka-vs-claude-strava` |
| best ai cycling coach, what is the best ai cycling coach | **Covered** — `compare/which-ai-cycling-training-app` |
| cycling coach ai erfahrungen / italiano / opiniones | **Drop** — not en-au |
| aicyclingcoach (Instagram) | **Drop** — not a search term |

## What is genuinely uncovered — seven angles

These are the only rows that justify a new page, and each maps to a real question a rider is
asking rather than a term we already own:

| # | Intent | Keywords | Angle |
|---|---|---|---|
| 1 | Free | best free ai cycling coach, ai cycling coach free | What you actually get free, and where free stops working |
| 2 | Price | cycling coach ai cost, cycling coach ai price | What AI coaching costs against a human coach |
| 3 | FTP | ai cycling coach ftp | Whether an AI coach can read FTP without a test — **the strongest one**, same argument as carousel 1 |
| 4 | DIY | cycling coach ai prompt, chatgpt ai cycling coach | Using ChatGPT as a coach: what it does well and where it fails |
| 5 | Social proof | ai cycling coach reddit, best ai cycling coach reddit | What cyclists on Reddit actually say about AI coaching — we have the research already |
| 6 | Review | ai cycling coach review | Honest review-style piece |
| 7 | App | ai cycling coach app *(vol 10)* | The highest-volume term in the set |

**Seven posts.** At a post a day that is one week of material.

## The gap this exposes

One seed term cannot feed a publishing schedule. To sustain even two a week, the keyword pipeline
needs more seeds. Candidates, all straight from what we already know riders ask
(`VoiceOfTheCyclist.md`, the Reddit research, and the carousel symptom bank):

`cycling training plan` · `ftp test` · `cycling coach cost` · `training for a gran fondo` ·
`how many hours to train cycling` · `overtraining cycling` · `zone 2 cycling` ·
`adaptive training` · `cycling training app` · `masters cycling training`

Each of those is a fresh AnswerThePublic export and 20–30 more angles.

## Existing posts — the quality bar to match

Five posts, 1,600–2,433 words, specific and genuinely useful. Frontmatter shape:

```yaml
title, description, pubDate, heroImage, heroImageAlt, category, tags[]
```

`heroImage` points at `/images/blog/<slug>.png`. Note the content schema in
`src/content/config.ts` declares only title/description/pubDate/updatedDate/heroImage/heroImageAlt
— `category` and `tags` are in the files but not in the schema, so they are being silently
dropped rather than used.
