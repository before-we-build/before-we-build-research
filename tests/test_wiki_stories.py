from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from wiki_quality_common import REPO_ROOT, load_wiki_pages
from wiki_stories import LANGS, STUDIES, _check_copy, _choice, article_entry, build_stories, load_stories
from wiki_stories.labs import LABS


class StoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        groups = {}
        paths = {}
        for page in load_wiki_pages(REPO_ROOT):
            groups.setdefault(page.translation_group, {})[page.language] = page
            paths[page.path.stem] = page.path.relative_to(REPO_ROOT / "wiki").with_suffix(".html").as_posix()
        cls.stories = load_stories(groups)
        cls.links = paths
        cls.groups = groups
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.root = Path(cls.temp.name)
        build_stories(cls.root, cls.stories, groups, paths)

    def test_all_turns_are_reachable_in_every_language(self):
        self.assertEqual(len(self.stories), 10)
        slugs = [story["slug"] for story in self.stories]
        expected = [turn for slug in slugs for turn in (slug, slug + "-2")]
        for lang in LANGS:
            data = (self.root / f"stories-{lang}.html").read_text(encoding="utf-8")
            ids = re.findall(r' id="([^"]+)"', data)
            self.assertEqual(len(ids), len(set(ids)))
            self.assertTrue(set(re.findall(r'href="#([^"]+)"', data)) <= set(ids))
            self.assertEqual(re.findall(r'<section class="stage [^"]+" id="([^"]+)"', data), expected)
            self.assertEqual(re.findall(r'class="forward" href="#([^"]+)"', data), expected[1:] + ["recap"])
            self.assertEqual(re.findall(r'class="back" href="#([^"]+)"', data), ["episodes"] + expected[:-1])
            self.assertEqual(data.count('<details class="choice">'), 40)
            self.assertEqual(data.count('<p class="feedback">'), 40)
            self.assertEqual(data.count('<p class="takeaway">'), 10)
            for slug in slugs:
                target = self.links[self.groups[slug][lang].path.stem]
                self.assertEqual(data.count(f'class="article-link" href="{target}"'), 2)
                entry = article_entry(slug, set(slugs), "../", lang)
                self.assertIn(f'href="../stories-{lang}.html#{slug}"', entry)
            for url in STUDIES.values():
                self.assertEqual(data.count(f'href="{url}"'), 2)
            self.assertEqual(article_entry("other", set(slugs), "./", lang), "")
            self.assertEqual(data.count('<input type="range"'), len(LABS))
            for name, low, high, step, default, labels in LABS.values():
                self.assertIn(f'data-lab="{name}" hidden', data)
                self.assertIn(labels[lang][0], data)
                self.assertIn(f'min="{low}" max="{high}" step="{step}" value="{default}"', data)

    def test_disclosures_preserve_text_and_cannot_inject_markup(self):
        html = _choice({"text": "<i>try</i>", "feedback": "A & B"}, "A")
        self.assertIn("&lt;i&gt;try&lt;/i&gt;", html)
        self.assertIn("A &amp; B", html)
        self.assertNotIn("<i>", html)

    def test_invalid_stories_fail_to_build(self):
        for mutation in ("missing", "blank", "duplicate", "no-twist"):
            copy = json.loads(json.dumps(self.stories[0]["ru"]))
            choices = copy["rounds"][0]["choices"]
            if mutation == "missing":
                choices.pop()
            elif mutation == "blank":
                choices[0]["feedback"] = " "
            elif mutation == "duplicate":
                choices[1]["feedback"] = choices[0]["feedback"]
            else:
                del copy["twist"]
            with self.assertRaises(ValueError, msg=mutation):
                _check_copy(copy)
        with self.assertRaisesRegex(ValueError, "No active source"):
            load_stories({})

    def test_each_illustration_is_a_standalone_svg(self):
        for story in self.stories:
            path = self.root / "story-art" / (story["slug"] + ".svg")
            svg = ElementTree.parse(path).getroot()
            self.assertEqual(svg.attrib["viewBox"], "0 0 480 280")
            for node in svg.iter():
                if "href" in node.attrib:
                    self.assertTrue(node.attrib["href"].startswith("#"))
