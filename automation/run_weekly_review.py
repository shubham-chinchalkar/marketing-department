#!/usr/bin/env python3
"""Run the Weekly Marketing Review end to end.

    python3 automation/run_weekly_review.py --scorecard my-scorecard.xlsx
    python3 automation/run_weekly_review.py --csv-url "https://docs.google.com/.../pub?output=csv"

Safe by default: with no ANTHROPIC_API_KEY (or with --dry-run) it only writes the
numbers report and the exact prompt it would send, and sends nothing anywhere.
Reads: ANTHROPIC_API_KEY, MODEL (default claude-sonnet-5-5), SCORECARD_CSV_URL,
SLACK_WEBHOOK_URL (optional).
"""
import argparse
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(ROOT / "scripts"))
import scorecard  # noqa: E402
from build_skills import compose  # noqa: E402

DEFAULT_MODEL = "claude-sonnet-5-5"


def load_rows(args):
    if args.scorecard:
        if args.scorecard.lower().endswith(".csv"):
            return scorecard.rows_from_csv_text(Path(args.scorecard).read_text(encoding="utf-8"))
        return scorecard.rows_from_xlsx(args.scorecard)
    url = args.csv_url or os.environ.get("SCORECARD_CSV_URL")
    if url:
        with urllib.request.urlopen(url, timeout=30) as r:  # nosec - user-provided URL
            return scorecard.rows_from_csv_text(r.read().decode("utf-8"))
    raise SystemExit("Give me a scorecard: --scorecard FILE or --csv-url URL (or set SCORECARD_CSV_URL).")


def read_hq(hq_dir, limit=20000):
    if not hq_dir:
        return ""
    parts = []
    for p in sorted(Path(hq_dir).glob("*.md")):
        parts.append(f"### {p.name}\n{p.read_text(encoding='utf-8')}")
    return "\n\n".join(parts)[:limit]


def build_prompt(report_md, notes, hq_text):
    prompt = ["Run this week's Weekly Marketing Review.",
              "Use the numbers report below exactly as given; do not recalculate it.", "", report_md]
    if notes:
        prompt += ["", "What happened this week:", notes]
    if hq_text:
        prompt += ["", "Marketing HQ files:", hq_text]
    return "\n".join(prompt)


def call_model(system, prompt, model):
    try:
        import anthropic
    except ImportError:
        raise SystemExit("Install the SDK first:  pip install anthropic")
    client = anthropic.Anthropic()
    msg = client.messages.create(model=model, max_tokens=2000, system=system,
                                 messages=[{"role": "user", "content": prompt}])
    return "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")


def post_slack(text):
    url = os.environ.get("SLACK_WEBHOOK_URL")
    if not url:
        return False
    body = json.dumps({"text": text[:3500]}).encode()
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=30)  # nosec - user-provided webhook
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--scorecard", help="scorecard .xlsx (or .csv export of the Weekly scorecard tab)")
    ap.add_argument("--csv-url", help="published-to-web CSV link of the Weekly scorecard tab")
    ap.add_argument("--hq-dir", help="folder with your ten HQ .md files (optional)")
    ap.add_argument("--notes", default="", help="what happened this week (launches, holidays, ad changes)")
    ap.add_argument("--out", default="output", help="where to write the review (default: output/)")
    ap.add_argument("--dry-run", action="store_true", help="never call the model or Slack")
    args = ap.parse_args(argv)

    report = scorecard.analyse(load_rows(args))
    report_md = scorecard.to_markdown(report)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stamp = dt.date.today().isoformat()
    (out / f"numbers-{stamp}.md").write_text(report_md + "\n", encoding="utf-8")

    skill = compose(ROOT / "skills-src" / "weekly-marketing-review")
    prompt = build_prompt(report_md, args.notes, read_hq(args.hq_dir))
    if args.dry_run or not os.environ.get("ANTHROPIC_API_KEY"):
        (out / f"prompt-{stamp}.md").write_text(prompt + "\n", encoding="utf-8")
        print(report_md)
        print(f"\n[dry run] No model call made. Files written to {out}/")
        return 0
    review = call_model(skill, prompt, os.environ.get("MODEL", DEFAULT_MODEL))
    (out / f"weekly-review-{stamp}.md").write_text(review + "\n", encoding="utf-8")
    print(review)
    if post_slack(review):
        print("\nPosted to Slack.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
