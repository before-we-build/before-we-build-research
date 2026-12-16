from __future__ import annotations

import io
import json
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from wiki_reader import CUSTOM_ROUTES, reading_route
from build_wiki_site import WIKI_CSS, build_site, render_markdown_to_html


class WikiSiteReadabilityTests(unittest.TestCase):
    def render(self, text):
        return render_markdown_to_html(text, "ru", {}, title_map={})[0]

    def test_source_wrapping_does_not_fragment_paragraphs(self):
        rendered = self.render("Первая часть\nпродолжение мысли.\n\nНовый абзац.\n## Раздел\nТекст")
        self.assertIn("<p>Первая часть продолжение мысли.</p>", rendered)
        self.assertEqual(rendered.count("<p>"), 3)
        self.assertIn("<h2", rendered)
        self.assertEqual(self.render("Author  \nJournal\nname"), "<p>Author<br/>Journal name</p>")

    def test_lists_keep_sequence_and_wrapped_item_text(self):
        rendered = self.render("3. Обсудить\n   решение.\n4. Проверить\n\n- Первый\n  пункт\n- Второй")
        self.assertIn('<ol start="3"><li>', rendered.replace("\n", ""))
        self.assertIn("<li>Обсудить решение.</li>", rendered)
        self.assertIn("<li>Первый пункт</li>", rendered)
        self.assertEqual(rendered.count("<li>"), 4)

    def test_plain_links_use_titles_and_explicit_labels_are_preserved(self):
        rendered, _ = render_markdown_to_html(
            "[[sample-ru]] и [[sample-ru|свой текст]]", "ru",
            {"sample-ru": "concepts/sample-ru.html"}, wiki_root_prefix="../", title_map={"sample-ru": "Понятное название"},
        )
        self.assertIn('href="../concepts/sample-ru.html">Понятное название</a>', rendered)
        self.assertIn('>свой текст</a>', rendered)

    def test_code_and_table_remain_separate_from_paragraphs(self):
        rendered = self.render("Введение\n```text\nпервая\nвторая\n```\n\n| A | B |\n|---|---|\n| 1 | 2 |")
        self.assertIn("<p>Введение</p>", rendered)
        self.assertIn("первая\nвторая</code></pre>", rendered)
        self.assertIn("<td>2</td>", rendered)

    def test_table_words_stay_whole_inside_the_scroll_container(self):
        html = self.render("| Позиция | Аспект |\n|---|---|\n| 1 | Ne |")
        self.assertIn('<div class="table-container"><table>', html)
        self.assertIn("<th>Позиция</th>", html)
        self.assertIn("<td>Ne</td>", html)
        table_css = WIKI_CSS.split(".table-container {", 1)[1].split("}", 1)[0]
        self.assertIn("overflow-x: auto", table_css)
        self.assertIn("overflow-wrap: normal", table_css)

    def test_disclosure_rendering_escapes_text_and_preserves_code(self):
        rendered = self.render(
            "<details>\n<summary>A <b>question</b></summary>\n\n"
            "**A & B** → **Step two** → **C**\n\n— First.\n\n— Second.\n\n"
            "<details>\n<summary>Answer</summary>\n\nTry again.\n\n</details>\n</details>"
        )
        self.assertIn('<summary>A &lt;b&gt;question&lt;/b&gt;</summary>', rendered)
        self.assertIn('<ol class="reading-steps"><li>A &amp; B</li>', rendered)
        self.assertEqual(rendered.count('class="reading-line"'), 2)
        self.assertIn('<details class="reading-answer">', rendered)
        self.assertEqual(rendered.count("</details>"), 2)
        self.assertNotIn("<details open", rendered)
        self.assertNotIn("<details", self.render('<details open>\n<summary>Label</summary>'))
        code = self.render("```\n<details>\n<summary>Text</summary>\n</details>\n```")
        self.assertIn("&lt;details&gt;", code)
        with self.assertRaisesRegex(ValueError, "Unclosed"):
            self.render("<details>\n<summary>Question</summary>")

    def test_reading_links_use_markers_and_unique_anchors(self):
        body = "\n".join(f"<!-- section:{key} -->\n## A & B" for key in (
            "source-claims", "source-evidence", "source-limitations"
        ))
        rendered, toc = render_markdown_to_html(body, "en", {})
        route = reading_route(toc, "en", "sample")
        for anchor in ("a-b", "a-b-2", "a-b-3"):
            self.assertIn(f'id="{anchor}"', rendered)
            self.assertIn(f'href="#{anchor}"', route)
        self.assertEqual(route.count("A &amp; B"), 3)
        self.assertEqual(reading_route(toc[:-1], "en", "sample"), "")

    def test_reader_and_guided_examples_across_languages(self):
        examples = {
            "start-here", "latent-process", "michelangelo-phenomenon",
            "strategic-compatibility", "tactical-compatibility",
            "operational-compatibility", "value-moral-compatibility",
            "guo-gong-yang-executive-social-hyperscanning-2026",
            "joel-eastwick-finkel-machine-learning-relationships-2020",
            "rossignac-milon-bolger-higgins-merged-minds-2021",
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with redirect_stdout(io.StringIO()):
                build_site(root)
            self.assertTrue((root / "wiki-reader.js").is_file())
            index = json.loads((root / "search-index.json").read_text(encoding="utf-8"))
            guided, scenes = set(), set()
            for page in index:
                file = page["url"]
                key = page["group"], page["lang"]
                data = (root / file).read_text(encoding="utf-8")
                prefix = "../" if "/" in file else "./"
                self.assertIn(f'src="{prefix}wiki-reader.js"', data, file)
                self.assertIn('<details class="wiki-audio" hidden>', data, file)
                route = re.search(r'<div class="reading-route">(.*?)</div>', data)
                if route:
                    self.assertIn('data-status="active"', data, file)
                    targets = re.findall(r'href="#([^"]+)"', route[1])
                    self.assertEqual(len(set(targets)), 3, file)
                    for target in targets:
                        self.assertEqual(data.count(f'id="{target}"'), 1, file)
                    guided.add(key)
                if 'class="reading-scene"' in data:
                    self.assertIn(key, guided)
                    self.assertEqual(data.count('class="reading-answer"'), 1, file)
                    self.assertEqual(data.count('class="reading-line"'), 2, file)
                    self.assertEqual(data.count('class="reading-steps"'), 2, file)
                    scenes.add(key)
            for group in set(CUSTOM_ROUTES) | examples:
                for lang in ("en", "ru", "uk"):
                    self.assertIn((group, lang), guided)
                    if group in examples:
                        self.assertIn((group, lang), scenes)
            for group in {slug for slug, _ in guided}:
                for peer in ("en", "ru", "uk"):
                    self.assertIn((group, peer), guided)

    def test_built_root_and_nested_pages_have_readable_working_navigation(self):
        with tempfile.TemporaryDirectory() as directory:
            with redirect_stdout(io.StringIO()):
                build_site(Path(directory))
            root = Path(directory)
            start = (root / "start-here-ru.html").read_text(encoding="utf-8")
            article = (root / "concepts/main-idea-ru.html").read_text(encoding="utf-8")
            self.assertEqual(start.count("<h1"), 1)
            self.assertEqual(article.count("<h1"), 1)
            self.assertIn('href="./start-here-en.html"', start)
            self.assertIn('href="../concepts/main-idea-en.html"', article)
            self.assertIn('href="./concepts/main-idea-ru.html"', start)
            self.assertIn('href="../concepts/four-level-compatibility-architecture-ru.html"', article)
            self.assertNotIn(">Latent Process</a>", article)
            self.assertNotIn("four-levels-of-compatibility-", article)


if __name__ == "__main__":
    unittest.main()
