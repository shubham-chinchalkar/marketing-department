# Getting started (step-by-step, no technical skills needed)

You'll need: a Claude account, about an hour, and your own words about your business. Nothing to install on your computer.

The easiest route is the **setup page** (`index.html`, or its published web address). This guide is the same journey in writing.

## Step 1: Download the skills

1. Open the [`dist/`](../dist) folder in this repository and download **`all-skills.zip`** (or use the buttons on the setup page).
2. Unzip it once. You'll see 13 smaller zip files, one per skill.
3. **Leave those 13 zips zipped.**

Starting small? Use just these three: `marketing-team-lead.zip`, `weekly-marketing-review.zip`, `brand-guard.zip`.

## Step 2: Add the skills to Claude

1. Open Claude and go to **Settings**. Make sure file creation and code execution is switched on. (On Team or Enterprise plans your administrator controls this.)
2. Open the **Skills** area (it's under *Customize*). Choose to add or upload a skill, and pick one skill zip.
3. Repeat for each skill, then check each one is switched on.

Claude's menus change from time to time. If yours look different, search "upload a skill" in Claude's Help Center.

## Step 3: Build your Marketing HQ

Your HQ is ten short files about your business. Every skill reads them, which is why the results sound like you instead of generic.

**Option A, in your browser:** on the setup page, answer the questions (15 to 20 minutes) and press **Create my 10 files**. A zip downloads to your computer. Leave anything blank that you don't know. It will say `[To confirm]`.

**Option B, with Claude:** after step 2, start a chat and say **Build my Marketing HQ**. The HQ Builder skill interviews you in short rounds. It works best if you start by pasting your website text, a few posts you're proud of and some customer reviews.

Tips for good files:
- Use your customers' own words for their problems. Copy them from reviews, emails and call notes.
- Be honest in the proof bank. Only list results you can back up, and note which clients agreed to be named.
- If you don't know something, leave it as `[To confirm]`. A gap is better than a guess.

## Step 4: Put your HQ in a Claude Project

1. In Claude, create a **Project** called **Marketing HQ**.
2. Add your ten files to the project's knowledge.
3. From now on, do your marketing chats inside this project.

Try: *What should I focus on in my marketing this week?*

## Step 5: Run your first Monday review

1. Open `scorecard.xlsx` (download it from the setup page). Open it in Excel, or upload it to Google Drive and open with Google Sheets.
2. On **Weekly scorecard**, type over the grey example row with last week's numbers. Replace the yellow targets with your own. Pick your currency symbol on the **How to use** tab.
3. Copy the summary table at the top and paste it into a chat in your project: *Run my Weekly Marketing Review. Here is my scorecard summary: [paste]*

The review tells you what's on track, what's unusual and what your three priorities are.

Enter one row every Monday, in order, with no gaps. The summary compares your latest week with last week and with the average of the four weeks before it. That average appears once you have five weeks of numbers.

## Using the department day to day

| I want to... | Say... |
|---|---|
| Not sure where to start | "What should I focus on this week?" (Marketing Team Lead) |
| Check something before it goes out | "Check this before it goes live: [draft]" (Brand Guard) |
| Know what I'm known for | Paste your last 30 posts: "What am I known for?" |
| Get more from one good post | "Repurpose this: [post]" |
| Write a page or email | "Write a landing page for [offer]" |
| Plan a campaign | "Brief this campaign: [idea]" |
| Fix an offer that isn't selling | Paste the reasons people said no: "Help me improve my offer" |
| Meta ad ideas | "Give me new ad angles for [offer]" |
| Clean up Google Ads | Paste a search terms report: "What negatives should I add?" |
| Watch competitors | "What are my competitors up to?" |
| Win a deal against a rival | "A prospect is also talking to [rival]. Build a battlecard." |

## Troubleshooting

**A skill isn't being used.** Check it's switched on in the Skills list. Say plainly what you want, and work inside your Marketing HQ project.

**Claude asks for things I already told it.** Check the HQ files are in the project, and that the relevant file isn't `[To confirm]`.

**The answer sounds generic.** Your HQ is probably thin. Add real customer phrases (file 02), writing samples (file 04) and proof (file 05), then say "refresh my HQ".

**Claude put in a number, quote or client name I never gave it.** Don't publish it. Tell Claude to rewrite using only your proof bank. The skills are told not to invent things, but you are the final check.

**The scorecard summary looks empty.** Enter weeks in order starting from the first row, and fill in "Audience reached" for each week. The latest week is the last row with that filled in.

**The Monday review says "small numbers".** It means your usual weekly count is under 10, so a change of one or two isn't a trend. Read it as plain counts.

**I'd like Claude to do this on a schedule.** See [AUTOMATION.md](AUTOMATION.md).

## Keeping it current

Once a month, say **refresh my HQ** in your project. It asks what's changed and updates only the files that need it. Ten minutes a month keeps the whole department sharp. Add every new result, review and mention to your proof bank.
