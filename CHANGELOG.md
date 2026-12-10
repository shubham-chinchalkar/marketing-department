# Changelog

## Unreleased
- Four new skills: Email Sequence Writer, SEO and AI Search Auditor, Content Calendar Planner and Client Report Writer (17 skills in total). Marketing Team Lead now routes to them, and the page has samples, team cards, a picker entry and three new flows for them. Fixes the Team Lead's specialist count.
- Visual redesign: new indigo and teal palette, dark hero with a department card, sans-serif type, alternating section backgrounds, refreshed cards, buttons and footer, in light and dark mode.
- New "What your team can do" section: every specialist's jobs, what to give it, what you get, how it works and a copy-ready prompt, plus six step-by-step flows (launch a campaign, a month of content, fix an offer, win a deal, Google Ads, your Monday), how the skills hand work to each other, and what the team does not do.
- Demo and setup page, reworked: a "before you start" section (plans, time, cost, who it is and isn't for), a diagram of how the pieces fit, a "which skill do I need?" picker, hand-written samples for all 13 skills (was 5), a "your week" routine, a longer help section.
- HQ builder: groups collapse and show how many questions are answered, a made-up example you can load to see the files, a live preview of any file before download, and an inline confirm instead of a browser pop-up.
- Fixed unreadable primary buttons in dark mode (white text on a light green background).
- Accessibility: skip link, main landmark, larger tap targets, reduced-motion and print styles, a status message instead of a live region that re-read each sample.
- Search and sharing: canonical link, Open Graph and Twitter cards with a share image, theme colour, favicon and structured data.
- Download links are plain HTML with file sizes, so they work without JavaScript. The automation link no longer depends on the address bar.
- New tests keep the page consistent with the repository (downloads exist, every skill is listed and has a sample, metadata present, example answers match the form).

## 1.0.0
- All 13 skills rewritten. Every skill now carries the Awareness Ladder and Proof Pyramid definitions, so each works when installed on its own.
- Marketing Team Lead has a working method for every specialist, including the Ops Manager role, and clearer boundaries against overlapping skills.
- Brand Guard checks all 12 pre-publish habits (added: customer's own words, message match).
- Weekly Marketing Review: the baseline excludes the latest week, small numbers aren't flagged as percentages, and the weakest funnel step is judged against its own history.
- Competitor Watch compares against a dated snapshot; HQ Builder keeps that snapshot in file 07.
- Counting (characters, averages, percentages) is done in code.
- Scorecard workbook: row-aligned latest week and average, a flag column, funnel rates, an offer-share check on the calendar, a currency setting.
- New: demo and onboarding site, in-browser HQ builder, automation runner with tests, GitHub Actions workflows.
