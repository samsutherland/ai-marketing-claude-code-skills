# AI Marketing Skills for Claude Code

**Marketing frameworks that Claude Code actually executes.**

Not guides. Not courses. *Skills* — packaged expertise your AI coding agent loads and follows.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Skills](https://img.shields.io/badge/Skills-65-green.svg)](#available-skills)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Native-blueviolet.svg)](#installation)
[![Also Works](https://img.shields.io/badge/Also%20Works-OpenClaw%20%7C%20Copilot%20%7C%20Cursor-gray.svg)](#compatibility)

> **65 marketing skills** spanning strategy, content, SEO/AEO, CRO, channels, growth, and analytics — plus a handful of personal productivity skills. Most read a shared [marketing-context](./marketing-context/SKILL.md) file so you never repeat your positioning, ICP, or brand voice. [Jump to the catalog →](#available-skills)

---

## What Are Agent Skills?

Agent Skills are an [open standard](https://agentskills.ai) for packaging expertise as instructions that AI agents can follow.

**Traditional content:** You read it → You apply it → You forget half of it.

**Agent Skills:** Your agent reads it → Your agent applies it → Every time. Perfectly.

Think of it like giving Claude Code a playbook written by an expert. Instead of prompting from scratch every time, the skill provides the framework, questions, and output format automatically.

---

## Quick Install (Claude Code)

```bash
# Clone the repo
git clone https://github.com/BrianRWagner/ai-marketing-claude-code-skills.git

# Copy skills to Claude Code's skills folder
mkdir -p ~/.claude/skills
cp -r ai-marketing-claude-code-skills/* ~/.claude/skills/
```

That's it. Claude Code will now automatically use these skills when you mention related topics.

---

## Available Skills

**65 skills across 10 areas.** Skills load automatically when you mention a related topic — you don't invoke them by name. The tables below are a map, not a menu.

**Start here:** run [marketing-context](./marketing-context/SKILL.md) once per project. It captures positioning, ICP, brand voice, and proof points into `.claude/product-marketing-context.md` — the file every other marketing skill reads before asking you anything. Not sure which skill fits? [marketing-ops](./marketing-ops/SKILL.md) and [marketing-skills](./marketing-skills/SKILL.md) route you to the right one.

### 🧭 Foundations & Strategy

| Skill | What it does |
|-------|--------------|
| [marketing-context](./marketing-context/SKILL.md) | The foundational context doc every marketing skill reads. Run first. |
| [marketing-strategy-pmm](./marketing-strategy-pmm/SKILL.md) | Positioning (April Dunford), ICP definition, GTM, battlecards, launches |
| [marketing-principles](./marketing-principles/SKILL.md) | Timeless strategy frameworks from the masters (Drucker, Ogilvy, Godin) |
| [marketing-psychology](./marketing-psychology/SKILL.md) | 70+ behavioral-science mental models applied to marketing problems |
| [marketing-ideas](./marketing-ideas/SKILL.md) | 139 proven SaaS marketing tactics, matched to your stage and resources |
| [marketing-demand-acquisition](./marketing-demand-acquisition/SKILL.md) | Demand gen, paid-spend optimization, SEO, and partnership strategy |
| [brand-guidelines](./brand-guidelines/SKILL.md) | Color, typography, logo, voice, and tone — document or enforce a brand system |

### ✍️ Content & Copy

| Skill | What it does |
|-------|--------------|
| [content-strategy](./content-strategy/SKILL.md) | Plan what to create — pillars, topic clusters, content calendars |
| [content-production](./content-production/SKILL.md) | Take a topic from blank page to published-ready piece |
| [content-humanizer](./content-humanizer/SKILL.md) | Strip AI tells and inject real brand voice into a draft |
| [copywriting](./copywriting/SKILL.md) | Write/rewrite page copy — homepage, landing, pricing, feature, about |
| [copy-editing](./copy-editing/SKILL.md) | Edit and polish existing copy through multiple focused passes |
| [voice-extractor](./voice-extractor/SKILL.md) | Extract a writer's voice DNA from samples into a reusable voice guide |
| [newsletter-creation-curation](./newsletter-creation-curation/SKILL.md) | Industry-adaptive B2B newsletter creation and curation |
| [case-study-builder](./case-study-builder/SKILL.md) | Turn client wins into proposal, social-proof, and sales-story formats |
| [testimonial-collector](./testimonial-collector/SKILL.md) | Gather, score, and format client testimonials systematically |
| [prompt-engineer-toolkit](./prompt-engineer-toolkit/SKILL.md) | Versioned, A/B-tested marketing prompts + AI-content governance |

### 🔍 SEO & AI Search

| Skill | What it does |
|-------|--------------|
| [seo-audit](./seo-audit/SKILL.md) | Diagnose technical and on-page SEO issues |
| [programmatic-seo](./programmatic-seo/SKILL.md) | Build SEO pages at scale from templates + data |
| [schema-markup](./schema-markup/SKILL.md) | Implement/audit structured data for rich results and AI search |
| [site-architecture](./site-architecture/SKILL.md) | URL hierarchy, internal linking, navigation, topic-cluster structure |
| [aeo](./aeo/SKILL.md) | Optimize content to get cited by ChatGPT, Perplexity, Claude, Gemini |
| [ai-discoverability-audit](./ai-discoverability-audit/SKILL.md) | Audit how AI assistants actually describe your brand |
| [competitor-alternatives](./competitor-alternatives/SKILL.md) | Build "vs" and "alternative" comparison pages |
| [app-store-optimization](./app-store-optimization/SKILL.md) | ASO — keyword research, metadata, rankings for iOS/Android |

### 📈 Conversion (CRO)

| Skill | What it does |
|-------|--------------|
| [page-cro](./page-cro/SKILL.md) | Optimize any marketing page (homepage, landing, pricing, feature, blog) |
| [signup-flow-cro](./signup-flow-cro/SKILL.md) | Optimize signup, registration, and trial-activation flows |
| [onboarding-cro](./onboarding-cro/SKILL.md) | Improve post-signup activation, first-run, and time-to-value |
| [form-cro](./form-cro/SKILL.md) | Optimize non-signup forms (lead, contact, demo, checkout) |
| [popup-cro](./popup-cro/SKILL.md) | Optimize popups, modals, overlays, slide-ins, and banners |
| [paywall-upgrade-cro](./paywall-upgrade-cro/SKILL.md) | Optimize in-app paywalls, upgrade screens, and feature gates |
| [ab-test-setup](./ab-test-setup/SKILL.md) | Design experiments, variants, and significance thresholds |

### 🚀 Growth & Monetization

| Skill | What it does |
|-------|--------------|
| [pricing-strategy](./pricing-strategy/SKILL.md) | Tier structure, value metrics, pricing pages, price increases |
| [launch-strategy](./launch-strategy/SKILL.md) | Plan product/feature launches, Product Hunt, and GTM momentum |
| [free-tool-strategy](./free-tool-strategy/SKILL.md) | Engineering-as-marketing — calculators, generators, graders for leads |
| [referral-program](./referral-program/SKILL.md) | Design and optimize referral/affiliate programs |
| [churn-prevention](./churn-prevention/SKILL.md) | Cancel flows, save offers, exit surveys, and dunning sequences |

### 📣 Channels & Distribution

| Skill | What it does |
|-------|--------------|
| [paid-ads](./paid-ads/SKILL.md) | Paid campaign strategy across Google, Meta, LinkedIn, X |
| [ad-creative](./ad-creative/SKILL.md) | Generate and iterate ad copy, headlines, and creative variations |
| [social-content](./social-content/SKILL.md) | Create/schedule posts across LinkedIn, X, Instagram, TikTok, Facebook |
| [social-media-manager](./social-media-manager/SKILL.md) | Multi-platform social strategy, calendars, community management |
| [x-twitter-growth](./x-twitter-growth/SKILL.md) | X/Twitter-specific growth engine — threads, algorithm, competitive intel |
| [tweet-draft-reviewer](./tweet-draft-reviewer/SKILL.md) | Score tweet drafts against 8 voice rules and rewrite weak ones |
| [linkedin-authority-builder](./linkedin-authority-builder/SKILL.md) | LinkedIn authority system — pillars, formats, posting rhythm |
| [linkedin-profile-optimizer](./linkedin-profile-optimizer/SKILL.md) | Audit + rewrite a LinkedIn profile, with AI-visibility checklist |
| [social-card-gen](./social-card-gen/SKILL.md) | Generate platform-specific social post variants from one source |
| [email-sequence](./email-sequence/SKILL.md) | Lifecycle/nurture/drip email flows for opted-in subscribers |
| [cold-email](./cold-email/SKILL.md) | B2B cold email — voice by seniority, deliverability, sequence scoring |
| [cold-outreach-sequence](./cold-outreach-sequence/SKILL.md) | Combined LinkedIn + email cold outreach sequences with research tiers |
| [webinar-marketing](./webinar-marketing/SKILL.md) | Full webinar/event funnel — registration, show-up, live-to-close |
| [youtube-full](./youtube-full/SKILL.md) | YouTube transcripts, search, channel/playlist data (TranscriptAPI) |
| [youtube-summarizer](./youtube-summarizer/SKILL.md) | Fetch transcripts + structured summaries (no API key) for repurposing |

### 📊 Analytics & Intelligence

| Skill | What it does |
|-------|--------------|
| [analytics-tracking](./analytics-tracking/SKILL.md) | GA4/GTM setup, event taxonomy, conversion tracking, data-quality audits |
| [campaign-analytics](./campaign-analytics/SKILL.md) | Multi-touch attribution, funnel conversion, ROI/ROAS/CPA |
| [social-media-analyzer](./social-media-analyzer/SKILL.md) | Engagement rates, ROI, and cross-platform benchmarking |
| [last30days](./last30days/SKILL.md) | 30-day trend research across Reddit, X, and web |
| [reddit-insights](./reddit-insights/SKILL.md) | Semantic Reddit search — pain points, niches, idea validation |

### 🔀 Routers & Orchestration

| Skill | What it does |
|-------|--------------|
| [marketing-ops](./marketing-ops/SKILL.md) | Central router — picks the right skill or orchestrates a multi-skill campaign |
| [marketing-skills](./marketing-skills/SKILL.md) | Directory of the library; routes to a single specialist |
| [content-creator](./content-creator/SKILL.md) | Deprecated redirect — routes legacy "content creator" requests |

### 🗂️ Personal Productivity & Ops

| Skill | What it does |
|-------|--------------|
| [plan-my-day](./plan-my-day/SKILL.md) | Energy-optimized, time-blocked daily plan (circadian + GTD) |
| [daily-briefing-builder](./daily-briefing-builder/SKILL.md) | Morning brief from your Obsidian vault — priorities, content, weather |
| [meeting-prep](./meeting-prep/SKILL.md) | Pre-meeting brief — participant research, agenda, sharp questions |
| [go-mode](./go-mode/SKILL.md) | Autonomous goal execution — plan, confirm, execute, report |
| [vault-cleanup-auditor](./vault-cleanup-auditor/SKILL.md) | Audit an Obsidian vault for stale drafts, dupes, and empty files |

---

## Installation

### Quick Install (any platform)

```bash
git clone https://github.com/BrianRWagner/ai-marketing-claude-code-skills.git
cd ai-marketing-claude-code-skills
bash scripts/install.sh
```

Auto-detects Claude Code, OpenClaw, Cursor, and Windsurf. Walks you through the rest.

**Flags:**
```bash
bash scripts/install.sh --all              # install to every detected platform
bash scripts/install.sh --platform=cursor  # specific platform only
bash scripts/install.sh --include-pro      # include pro/ skills (if purchased)
bash scripts/install.sh --dry-run          # preview without writing files
```

### Platform Support

| Platform | Install Location | File Used | Notes |
|----------|-----------------|-----------|-------|
| **Claude Code** | `~/.claude/skills/` | `SKILL.md` | Full detail, all phases |
| **OpenClaw** | `~/.openclaw/skills/` | `SKILL-OC.md` ¹ | Token-efficient edition |
| **Cursor** | `.cursor/rules/` (project) | `SKILL.md` → `.mdc` | Converted with rule frontmatter |
| **Windsurf** | `.windsurf/rules/` (project) | `SKILL.md` → `.md` | Converted with rule frontmatter |
| **Generic** | `./ai-marketing-skills/` | `SKILL.md` | Plain copy, any tool |

> ¹ **Dual-file system:** Each skill ships two versions — `SKILL.md` (Claude Code, verbose, all phases) and `SKILL-OC.md` (OpenClaw, condensed, ~200 lines, token-efficient). The installer automatically routes the right file to the right platform. If `SKILL-OC.md` isn't present yet for a skill, it falls back to `SKILL.md`.

### List Available Skills

```bash
bash scripts/list-skills.sh
```

### Convert to Platform Format

```bash
bash scripts/convert.sh --platform=cursor --output-dir=./.cursor/rules
bash scripts/convert.sh --all   # convert for all platforms into ./converted/
```

---

## Compatibility

| Platform | Status | Notes |
|----------|--------|-------|
| **Claude Code** | ✅ Native | Primary target |
| **OpenClaw** | ✅ Compatible | Works as-is, [optimized version available](https://github.com/BrianRWagner/ai-marketing-openclaw-skills) |
| **GitHub Copilot** | ✅ Compatible | Via .github/skills |
| **Cursor** | ✅ Compatible | Via rules/context |
| **ChatGPT** | ⚠️ Manual | Paste SKILL.md content |
| **Claude.ai** | ⚠️ Manual | Paste SKILL.md content |

---

## 🔥 Premium Skills (Gumroad)

Full Claude Code editions with structured reasoning phases, self-critique loops, and output precision.

→ [Browse all on Gumroad](https://brianrwagner.gumroad.com)

| Skill | Price | Link |
|-------|-------|------|
| AI Marketing Bundle (all 7) | $49 | [Buy →](https://brianrwagner.gumroad.com/l/brw-cc-marketing-bundle) |
| AI Discoverability Audit v2 | $19 | [Buy →](https://brianrwagner.gumroad.com/l/ai-discoverability-audit) |
| Founder Intelligence | $15 | [Buy →](https://brianrwagner.gumroad.com/l/brw-founder-intelligence) |
| Competitor Intel Brief | $12 | [Buy →](https://brianrwagner.gumroad.com/l/brw-competitor-intel-brief) |
| Morning Brief System | $14 | [Buy →](https://brianrwagner.gumroad.com/l/brw-morning-brief-system) |
| Brand Voice Extractor | $9 | [Buy →](https://brianrwagner.gumroad.com/l/brand-voice-extractor) |
| AI Employee Onboarding | $9 | [Buy →](https://brianrwagner.gumroad.com/l/brw-ai-employee-onboarding) |
| Brand Positioning Audit | $9 | [Buy →](https://brianrwagner.gumroad.com/l/brw-brand-positioning-audit) |
## About

Created by **Brian Wagner** — AI Marketing Architect

15+ years building marketing systems for Fortune 500s and startups. Now packaging that expertise for the AI era.

- 🌐 [brianrwagner.com](https://brianrwagner.com)
- 🐦 [@BrianRWagner](https://twitter.com/BrianRWagner)
- 💼 [LinkedIn](https://linkedin.com/in/brianrwagner)

---

## Contributing

Found an issue? Have an improvement?

1. Fork the repo
2. Make your changes
3. Submit a PR

All contributions welcome. Let's make these skills better together.

---

## License

MIT — Use freely. Attribution appreciated.

---

*Marketing frameworks that Claude Code actually executes.* 🔱
