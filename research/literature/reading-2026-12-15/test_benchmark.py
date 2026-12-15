"""Offline checks for the frozen benchmark and preprocessing rules."""
import csv
import json
import statistics
import unittest
from collections import defaultdict
from pathlib import Path

import benchmark as b


class BenchmarkTests(unittest.TestCase):
    def test_prose(self):
        text = """---
title: Never include me.
---
# A short title.
A [short text](https://example.net/page) follows.
This is still prose.

> This is a quote.

| first | second |
|---|---|
| A full sentence. | And another here. |

- Does this count?
- Fragment only
"""
        s = list(b.sentences(b.markdown(text)))
        self.assertEqual([x[0] for x in s], [['A', 'short', 'text', 'follows'],
                                               ['This', 'is', 'still', 'prose'],
                                               ['Does', 'this', 'count']])
        self.assertEqual(s[-1][1:], (True, True))
        self.assertEqual(b.passage(s, 5)['words'], 8)
        self.assertEqual(b.passage(s, 150, 'no_lists')['sentences'], 2)
        self.assertEqual(b.passage(s, 150, 'no_questions')['sentences'], 2)
        self.assertIsNone(b.score(s))

    def test_mathigon_widgets(self):
        text = "{.r} A triangle has [[three|four]] sides."
        _, paragraphs = next(b.units('textbooks', 'test', text))
        self.assertEqual(list(b.sentences(paragraphs))[0][0], ['A', 'triangle', 'has', 'sides'])

    def test_xml(self):
        a = '<article><abstract><p>Research text.</p></abstract><abstract abstract-type="executive-summary"><p>Digest text.</p></abstract></article>'
        self.assertEqual(list(b.paragraphs_xml(a, True)), [('Digest text.', False)])
        c = '<document><content><para>A <term>term</term>.</para><quote display="block"><para>Verse.</para></quote></content></document>'
        self.assertEqual(list(b.paragraphs_xml(c, False)), [('A term.', False)])

    def test_counts(self):
        self.assertEqual(b.syllables('BWB'), 5)
        self.assertEqual(b.syllables('GPT'), 3)
        self.assertEqual(b.syllables('table'), 2)
        self.assertEqual(b.rank({b.BWB: 2, 'tie': 2, 'leader': 3}), 2)

    def test_frozen_calculations(self):
        groups = defaultdict(list)
        with (b.HERE/'passages.csv').open(encoding='utf8') as f:
            for r in csv.DictReader(f):
                groups[r['project']].append(r)
                w, n, syl, chars = [int(r[k]) for k in ('words','sentences','syllables','letters')]
                self.assertGreaterEqual(w, 100)
                self.assertGreaterEqual(n, 4)
                self.assertAlmostEqual(float(r['fre']), 206.835 - 1.015*w/n - 84.6*syl/w, places=5)
                self.assertAlmostEqual(float(r['ari']), 4.71*chars/w + 0.5*w/n - 21.43, places=5)
        self.assertEqual(sum(map(len, groups.values())), 169)
        with (b.HERE/'projects.csv').open(encoding='utf8') as f:
            projects = list(csv.DictReader(f))
        self.assertEqual(len(groups), len(projects))
        for project in projects:
            rows = groups[project['project']]
            self.assertEqual(len(rows), int(project['n']))
            self.assertEqual(sum(int(r['words']) for r in rows), int(project['words']))
            for k in ['fre','short','extended','whole','no_questions','no_lists','ari']:
                nums = [float(r[k]) for r in rows if r[k]]
                self.assertEqual(len(nums), int(project[k+'_n']))
                self.assertAlmostEqual(statistics.median(nums), float(project[k]), places=5)
        self.assertEqual(b.rank({k['project']: float(k['fre']) for k in projects}), 5)

    def test_manifest(self):
        manifest = json.loads((b.HERE/'sources.json').read_text('utf8'))
        self.assertEqual(set(manifest), set(b.NAMES) | {'cmudict'})
        for name, rows in manifest.items():
            self.assertEqual(sorted(rows, key=lambda r: b.order(r[3])), rows)
            for group, repo, commit, path, checksum in rows:
                self.assertEqual(group, name)
                self.assertRegex(commit, '^[0-9a-f]{40}$')
                self.assertRegex(checksum, '^[0-9a-f]{64}$')
                self.assertNotIn('..', Path(path).parts)
                self.assertEqual(len(repo.split('/')), 2)


if __name__ == '__main__':
    unittest.main()
