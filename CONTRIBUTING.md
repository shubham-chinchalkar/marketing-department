# Contributing

Edit the sources, not the zips.

- Skills live in `skills-src/<name>/SKILL.src.md`. The three shared blocks (`{{HQ}}`, `{{FRAMEWORKS}}`, `{{STYLE}}`) are in `skills-src/_shared/`.
- After any change run `python3 scripts/build_skills.py`. It validates every skill and rebuilds `dist/` and `docs/downloads/`. Commit the rebuilt zips. `python3 scripts/build_skills.py --check` (also run by the tests on GitHub) fails if the zips no longer match the sources.
- Run the tests: `python3 -m unittest discover -s automation/tests -v`.
- The scorecard template is produced from the original workbook by `scripts/fix_workbook.py`; if you change the workbook, edit that script or replace `templates/scorecard.xlsx` and rebuild.
- Never commit real client names, numbers, API keys or HQ files. `.gitignore` covers the usual places.
