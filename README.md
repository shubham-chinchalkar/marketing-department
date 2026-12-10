# The Complete Marketing Department

[![Tests](https://github.com/shubham-chinchalkar/marketing-department/actions/workflows/ci.yml/badge.svg)](https://github.com/shubham-chinchalkar/marketing-department/actions/workflows/ci.yml) [![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE) [![Latest release](https://img.shields.io/github/v/release/shubham-chinchalkar/marketing-department?display_name=tag)](https://github.com/shubham-chinchalkar/marketing-department/releases)

A marketing team inside Claude, for founders, consultants, coaches and small teams who are also running the business.

**17 skills** (specialists), a **guided setup** that writes your Marketing HQ for you, a **Monday routine** and a **scorecard**. About an hour to set up. No coding needed. Free and open source (MIT).

> **New here?** Open the demo and setup page, which walks you through everything: **`docs/index.html`** (live at `https://shubham-chinchalkar.github.io/marketing-department/`). The full written guide is [docs/GETTING-STARTED.md](docs/GETTING-STARTED.md).

## What you get

| Part | What it is |
|---|---|
| **17 skills** | Marketing Team Lead, HQ Builder, Brand Guard, Founder Brand Auditor, Repurposer, Conversion Copywriter, Campaign Brief Writer, Offer Designer, Ad Angle Engine, Google Ads Operator, Competitor Watch, Battlecard Builder, Weekly Marketing Review, Email Sequence Writer, SEO and AI Search Auditor, Content Calendar Planner, Client Report Writer |
| **Marketing HQ** | Ten short files about your business that every skill reads, so output sounds like you and uses your real proof |
| **Two frameworks** | The Awareness Ladder (who you're talking to) and the Proof Pyramid (what evidence a claim needs), built into every skill |
| **Scorecard workbook** | Weekly numbers, a marketing calendar and a campaigns tab, with checks built in |
| **Demo and setup site** | Try each specialist, then build your HQ in the browser |
| **Optional automation** | Runs the Monday review on a schedule and sends it to you |

## Quick start (5 steps, no technical skills)

1. **Download the skills.** Get `all-skills.zip` from the setup page (or the [`dist/`](dist) folder). Unzip it once; you'll see one zip per skill. Don't unzip those.
2. **Add them to Claude.** In Claude, turn on file creation and code execution, then upload each skill zip in the Skills area and switch it on.
3. **Build your Marketing HQ.** On the setup page, answer the questions and press **Create my 10 files**. Anything left blank becomes `[To confirm]`, so nothing is guessed. Or open a chat and say *Build my Marketing HQ*.
4. **Create a Claude Project** called *Marketing HQ*, add the ten files, and do your marketing chats there.
5. **Run your first Monday review.** Fill in `scorecard.xlsx`, paste the summary into a chat and say *Run my Weekly Marketing Review*.

If you only install three skills first, make them **Marketing Team Lead**, **Weekly Marketing Review** and **Brand Guard**.

Stuck? See [Troubleshooting](docs/GETTING-STARTED.md#troubleshooting).

## Your week

- **Monday, 30 minutes:** fill in the scorecard, run the Weekly Marketing Review, act on the three priorities.
- **First Monday of the month, 1 hour:** run Competitor Watch and the Founder Brand Auditor, then refresh your HQ.
- **Each quarter, half a day:** plan the next quarter with the Head of Marketing and Brand Director work (use the Marketing Team Lead skill to guide you).

Before anything goes out, paste it into **Brand Guard**. You always read it yourself first: the department drafts and you decide.

## Optional: automate the Monday review

The runner reads your scorecard, calculates the numbers with code (so they are exact), asks Claude to write the review and three priorities, and can post it to Slack. It's safe by default: with no API key it only prints the numbers and writes the prompt.

```bash
python3 automation/run_weekly_review.py --scorecard my-scorecard.xlsx --dry-run
```

To run it on a schedule you need a **private** copy of this repository. See [docs/AUTOMATION.md](docs/AUTOMATION.md).

## Repository layout

```
docs/                 the demo and setup site (GitHub Pages) and the guides
docs/downloads/       the installable skill zips and the scorecard, served by the site
skills-src/           skill sources and the three shared blocks
dist/                 built skill zips (rebuilt by scripts/build_skills.py)
templates/            the scorecard workbook
automation/           the weekly review runner and its tests
scripts/              build_skills.py, fix_workbook.py
.github/workflows/    tests, and the (private-only) weekly review
```

## For contributors

```bash
python3 scripts/build_skills.py                       # validate and rebuild the zips
python3 -m unittest discover -s automation/tests -v   # run the tests
```

See [CONTRIBUTING.md](CONTRIBUTING.md). Publishing the site: [docs/PUBLISHING.md](docs/PUBLISHING.md).

## Privacy and honesty

- The setup page runs in your browser. Your answers are not uploaded.
- Never put real client data, keys or HQ files in a public repository. `.gitignore` helps, but check before you commit.
- Every skill is told never to invent statistics, testimonials, quotes or client names, and to use placeholders instead. Still read everything before it goes out, and check the rules of any ad platform you use.

## Licence

[MIT](LICENSE). Copyright (c) 2026 shubhamchinchalkar. See [NOTICE.md](NOTICE.md) for acknowledgements. This project is independent and is not affiliated with Anthropic.
