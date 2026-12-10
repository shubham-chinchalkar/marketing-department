#!/usr/bin/env python3
"""Build installable skill zips from skills-src/.

Usage:  python3 scripts/build_skills.py          (build)
        python3 scripts/build_skills.py --check  (verify zips match sources)

Each skills-src/<name>/SKILL.src.md has {{HQ}}, {{FRAMEWORKS}} and {{STYLE}}
placeholders that are replaced with the shared blocks in skills-src/_shared/.
Output: dist/<name>.zip (one per skill), dist/all-skills.zip, and a copy of
everything in docs/downloads/ for the website.
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "skills-src"
DIST = ROOT / "dist"
SITE = ROOT / "docs" / "downloads"
SHARED = {"HQ": "hq.md", "FRAMEWORKS": "frameworks.md", "STYLE": "style.md"}


def compose(skill_dir: Path) -> str:
    text = (skill_dir / "SKILL.src.md").read_text(encoding="utf-8")
    for key, fname in SHARED.items():
        block = (SRC / "_shared" / fname).read_text(encoding="utf-8").strip()
        text = text.replace("{{" + key + "}}", block)
    # Drop any blank-line runs left behind by a missing block.
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def validate(name: str, text: str) -> list:
    problems = []
    m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
    if not m:
        return [f"{name}: frontmatter must be exactly name + description"]
    if m.group(1) != name:
        problems.append(f"{name}: frontmatter name '{m.group(1)}' != folder")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        problems.append(f"{name}: invalid skill name")
    desc = m.group(2)
    if len(desc) > 1024:
        problems.append(f"{name}: description is {len(desc)} chars (max 1024)")
    if "<" in desc or ">" in desc:
        problems.append(f"{name}: description contains angle brackets")
    if "{{" in text or "}}" in text:
        problems.append(f"{name}: unresolved placeholder")
    return problems


FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # fixed so identical sources give identical zips


def add_bytes(z: zipfile.ZipFile, arcname: str, data: bytes) -> None:
    info = zipfile.ZipInfo(arcname, date_time=FIXED_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    z.writestr(info, data)


def check() -> int:
    """Fail if any committed zip's SKILL.md differs from what the sources build.
    Compares text, not bytes, because compression output varies between machines."""
    stale = []
    for name in sorted(p.name for p in SRC.iterdir() if p.is_dir() and not p.name.startswith("_")):
        want = compose(SRC / name)
        for folder in (DIST, SITE):
            z = folder / f"{name}.zip"
            try:
                with zipfile.ZipFile(z) as zf:
                    have = zf.read(f"{name}/SKILL.md").decode("utf-8")
            except (OSError, KeyError, zipfile.BadZipFile):
                have = None
            if have != want:
                stale.append(str(z.relative_to(ROOT)))
    if stale:
        print("Out of date (run: python3 scripts/build_skills.py):\n  " + "\n  ".join(stale), file=sys.stderr)
        return 1
    print("All skill zips match their sources.")
    return 0


def main() -> int:
    if "--check" in sys.argv:
        return check()
    names = sorted(p.name for p in SRC.iterdir() if p.is_dir() and not p.name.startswith("_"))
    DIST.mkdir(exist_ok=True)
    SITE.mkdir(parents=True, exist_ok=True)
    problems, built = [], []
    for name in names:
        text = compose(SRC / name)
        problems += validate(name, text)
        built.append((name, text))
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    # Clean old outputs so removed skills don't linger.
    for old in list(DIST.glob("*.zip")) + list(SITE.glob("*.zip")):
        old.unlink()
    with zipfile.ZipFile(DIST / "all-skills.zip", "w", zipfile.ZIP_DEFLATED) as allz:
        for name, text in built:
            one = DIST / f"{name}.zip"
            with zipfile.ZipFile(one, "w", zipfile.ZIP_DEFLATED) as z:
                add_bytes(z, f"{name}/SKILL.md", text.encode("utf-8"))
            add_bytes(allz, one.name, one.read_bytes())
    for z in DIST.glob("*.zip"):
        shutil.copy2(z, SITE / z.name)
    tpl = ROOT / "templates" / "scorecard.xlsx"
    if tpl.exists():
        shutil.copy2(tpl, SITE / "scorecard.xlsx")
    print(f"Built {len(built)} skills -> {DIST}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
