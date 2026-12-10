"""Checks that the demo and setup page stays consistent with the rest of the repository."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
PAGE = (DOCS / "index.html").read_text(encoding="utf-8")


class SiteTests(unittest.TestCase):
    def test_every_download_link_exists(self):
        links = set(re.findall(r'href="(downloads/[^"]+)"', PAGE))
        self.assertTrue(links)
        for link in links:
            self.assertTrue((DOCS / link).is_file(), link)

    def test_page_lists_every_skill_source(self):
        sources = {p.name for p in (ROOT / "skills-src").iterdir() if p.is_dir() and not p.name.startswith("_")}
        listed = set(re.findall(r'\{id:"([a-z-]+)"', PAGE))
        self.assertEqual(listed, sources)

    def test_every_skill_has_a_hand_written_sample(self):
        block = re.search(r"var SKILLS=\[(.*?)\n\];", PAGE, re.S).group(1)
        entries = re.findall(r'\{id:"[a-z-]+"', block)
        self.assertEqual(block.count("sample:{in:"), len(entries))

    def test_search_and_sharing_metadata(self):
        for needle in ['rel="canonical"', 'property="og:image"', 'name="twitter:card"',
                       'name="theme-color"', 'rel="icon"', 'application/ld+json']:
            self.assertIn(needle, PAGE, needle)
        desc = re.search(r'<meta name="description" content="([^"]+)"', PAGE).group(1)
        self.assertLessEqual(len(desc), 160)
        self.assertTrue((DOCS / "og.png").is_file())
        self.assertEqual(len(re.findall(r"<h1[ >]", PAGE)), 1)

    def test_accessibility_basics(self):
        self.assertIn('<html lang="en">', PAGE)
        self.assertIn('<main id="main">', PAGE)
        self.assertIn('class="skip"', PAGE)
        self.assertIn("prefers-reduced-motion", PAGE)

    def test_in_page_links_point_somewhere(self):
        ids = set(re.findall(r'\bid="([^"]+)"', PAGE))
        for target in set(re.findall(r'href="#([^"]+)"', PAGE)):
            self.assertIn(target, ids, target)

    def test_example_answers_match_the_form(self):
        questions = set(re.findall(r'\["([a-z0-9_]+)",', re.search(r"var Q=\[(.*?)\n\];", PAGE, re.S).group(1)))
        example = set(re.findall(r'([a-z0-9_]+):"', re.search(r"var EX=\{(.*?)\};", PAGE, re.S).group(1)))
        self.assertEqual(questions, example)

    def test_team_section_has_a_card_for_every_skill(self):
        sources = {p.name for p in (ROOT / "skills-src").iterdir() if p.is_dir() and not p.name.startswith("_")}
        cards = set(re.findall(r'id="t-([a-z-]+)"', PAGE))
        self.assertEqual(cards, sources)
        self.assertIn('id="team"', PAGE)
        self.assertEqual(PAGE.count('class="flowcard card"'), 6)

    def test_no_long_dashes_in_page_text(self):
        self.assertNotIn("—", PAGE)
        self.assertNotIn("–", PAGE)


if __name__ == "__main__":
    unittest.main()
