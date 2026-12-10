# Automating the Monday review

This is optional and a little technical. You can do everything else in this project without it.

## What it does

Every Monday, a scheduled job:

1. reads your scorecard (from a Google Sheet link),
2. calculates the numbers with code: latest week, last week, the average of the 4 weeks before it, status against target, flags, and the funnel,
3. asks Claude (using the Weekly Marketing Review skill) to turn them into a short review and three priorities,
4. saves the result and, if you set it up, posts it to Slack.

Because the numbers are calculated by code, the model doesn't do the arithmetic.

## Before you start: keep it private

**Run this only in a private copy of the repository.** In a public repository, workflow logs and downloadable results are public, and they would contain your marketing numbers. The weekly workflow refuses to run in a public repository.

1. On the repository page choose **Use this template** (or create a new private repository and upload the files).
2. Make sure the new repository is **Private**.

## What you need

- A private repository (above).
- An **Anthropic API key** from the Anthropic Console. API usage is billed separately from a Claude subscription, and one weekly review is a small request, but check current pricing.
- Your scorecard published as CSV:
  1. Upload `scorecard.xlsx` to Google Drive and open it with Google Sheets.
  2. **File > Share > Publish to web**.
  3. Choose the **Weekly scorecard** tab and the format **CSV**, then **Publish**. Copy the link.
  4. Anyone with that link can read the tab, so don't put anything sensitive in it.
- Optional: a Slack **incoming webhook** URL.

## Set it up on GitHub

1. In your private repository go to **Settings > Secrets and variables > Actions > New repository secret**.
2. Add `ANTHROPIC_API_KEY` and `SCORECARD_CSV_URL`. Optionally add `SLACK_WEBHOOK_URL`.
3. Open the **Actions** tab, choose **Weekly Marketing Review** and press **Run workflow** to test it.
4. Open the finished run and download the **weekly-review** result.

The schedule is in `.github/workflows/weekly-review.yml` (`cron`, in UTC). The default is Mondays at 02:30 UTC, which is 08:00 in India. Change it to suit you.

## Run it on your own computer

You'll need Python 3.10 or newer.

```bash
pip install -r automation/requirements.txt
# Safe test: calculates and prints, sends nothing
python3 automation/run_weekly_review.py --scorecard my-scorecard.xlsx --dry-run

# Full run
export ANTHROPIC_API_KEY=...       # on Windows: set ANTHROPIC_API_KEY=...
python3 automation/run_weekly_review.py --scorecard my-scorecard.xlsx \
  --hq-dir my-hq --notes "Launched the lead magnet on Tuesday"
```

Useful options: `--csv-url` (instead of a file), `--hq-dir` (folder with your HQ files for context), `--notes` (what happened this week), `--out` (output folder, default `output/`), `--dry-run`.

## What stays under your control

- It only **reads** your scorecard and **writes** a review. It doesn't publish, send emails, or change ad accounts.
- Read the review before you act on it. If a number looks wrong, check the scorecard for gaps or a broken tracker, because a sudden zero is usually a tracking problem.

## Going further

Later stages (monthly Competitor Watch, a content pipeline, ad-account connections) need more accounts and approvals than the weekly review. Add them one at a time, and keep a human approval step before anything is published or any ad change is applied.

## Limits

The workflow and the model call have not been run against live accounts in this repository's tests. The scorecard maths is covered by unit tests; try the dry run first, then one manual run, before relying on the schedule.
