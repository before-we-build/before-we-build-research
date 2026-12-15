'''English GitHub explainer pilot. Run at repository root with Python 3.12 and markdown-it-py==4.2.0.'''
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import html
import io
import json
import random
import re
import statistics as stat
import subprocess
import tarfile
import time
import urllib.request
import xml.etree.ElementTree as ET
from functools import lru_cache
from pathlib import Path

from markdown_it import MarkdownIt

HERE = Path(__file__).resolve().parent
NOW = '4988d0bcd8bfa2dc5210e461c67fab8e368443eb'
BEFORE = '696cbe6e62d8918cf4762a1bd6e1d1b044d74dc6'
START = 'c1bd86afd157f8b281a90b379163cbb24053715a'
BWB = 'Before We Build'
NAMES = {
    '3Blue1Brown.com': '3Blue1Brown',
    'apod-grid': 'APOD',
    'cognitive-biases': 'Cognitive Bias Atlas',
    'elife-article-xml': 'eLife digests',
    'osbooks-psychology': 'OpenStax Psychology',
    'statistics': 'Answering Questions with Data',
    'statsthinking21-core': 'Statistical Thinking',
    'textbooks': 'Mathigon',
}
MD = MarkdownIt('commonmark').enable('table')
WORD = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)*")
SPLIT = re.compile(r'(?<=[.!?])(?:[”"\')\]]*)\s+')
LEX = {}


def order(path):
    return hashlib.sha256(('bwb-read-1|' + path).encode()).hexdigest()


def source(cache, group, repo, sha, path, checksum):
    '''Use the pinned bytes or retrieve the raw file. Never execute repository code.'''
    local = cache / group / order(path)
    if not local.exists():
        url = f'https://raw.githubusercontent.com/{repo}/{sha}/{path}'
        local.parent.mkdir(exist_ok=True, parents=True)
        for attempt in range(3):
            try:
                with urllib.request.urlopen(url, timeout=45) as response:
                    data = response.read()
                break
            except OSError:
                if attempt == 2:
                    raise
                time.sleep(attempt + 1)
        if hashlib.sha256(data).hexdigest() != checksum:
            raise ValueError(path)
        local.write_bytes(data)
    data = local.read_bytes()
    if hashlib.sha256(data).hexdigest() != checksum:
        raise ValueError(path)
    return data.decode('utf-8-sig')


def wiki(commit):
    buf = subprocess.check_output(['git', 'archive', '--format=tar', commit, 'wiki'])
    with tarfile.open(fileobj=io.BytesIO(buf)) as archive:
        return {m.name: archive.extractfile(m).read().decode('utf-8-sig').replace('\r\n', '\n')
                for m in archive if m.name.endswith('-en.md')}


def load_dictionary(text):
    LEX.clear()
    for line in text.splitlines():
        word, phones = line.split(' ', 1)
        n = len(re.findall('[012]', phones.split('#')[0]))
        if n:
            LEX.setdefault(word, n)
    syllables.cache_clear()


@lru_cache(None)
def syllables(word):
    key = word.lower()
    if key in LEX:
        return LEX[key]
    # Unknown short vowelless capital strings are approximated as letter names.
    if re.fullmatch('[B-DF-HJ-NP-TV-XZ]{2,5}', word):
        return len(word) + 2 * word.count('W')
    stem = key.removesuffix("'s")
    if stem in LEX:
        return LEX[stem]
    n = len(re.findall('[aeiouy]+', stem))
    if stem.endswith('e') and not re.search(r'[^aeiouy]le$', stem):
        n -= 1
    return max(1, n)


def markdown(text):
    '''Yield paragraph text and list status. Keep labels, omit destinations and code.'''
    text = re.sub(r'\A---\n.*?\n---(?:\n|$)', '', text, flags=re.S)
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    text = re.sub(r'(?m)^.*(?:Русский|Українська).*\[\[.*$|^.*\[\[.*(?:Русский|Українська).*$', '', text)
    text = re.sub(r'\[\[([^\]\n]*)\]\]', lambda m: m[1].split('|')[-1] if '|' in m[1] else '', text)
    text = re.sub(r'(?ms)^<(Quote|Figure|Question|Interactive|Video|Spoiler)\b[^>]*?(?<!/)>'
                  r'.*?^</\1>\s*$', '\n', text)
    text = re.sub(r'(?ms)^<[A-Z][\w.]*(?=[ \n])[^>]*?/>', '\n', text)
    text = re.sub(r'(?m)^\{[.#][^}\n]*\}\s*', '', text)
    text = re.sub(r'(?m)^(?:import |export |const |:::|<[/a-zA-Z]+>).*$', '', text)
    text = re.sub(r'\$\$.*?\$\$|\$[^$\n]+\$|\\\(.*?\\\)|\\\[.*?\\\]', ' ', text, flags=re.S)
    depth = quoted = 0
    paragraph = False
    for token in MD.parse(text):
        if token.type in ('bullet_list_open', 'ordered_list_open'):
            depth += 1
        if token.type in ('bullet_list_close', 'ordered_list_close'):
            depth -= 1
        if token.type == 'blockquote_open':
            quoted += 1
        if token.type == 'blockquote_close':
            quoted -= 1
        if token.type == 'paragraph_open':
            paragraph = True
        if token.type == 'paragraph_close':
            paragraph = False
        if paragraph and not quoted and token.type == 'inline':
            value = ''.join(x.content if x.type == 'text' else ' ' if x.type in
                            ('softbreak', 'hardbreak', 'code_inline') else ''
                            for x in token.children)
            yield value, bool(depth)


def paragraphs_xml(text, digest):
    doc = ET.fromstring(text)
    if digest:
        abstract = doc.find('.//abstract[@abstract-type="executive-summary"]')
        if abstract is not None:
            for node in abstract.findall('p'):
                yield ''.join(node.itertext()), False
        return

    def walk(node, listed=False):
        tag = node.tag.split('}')[-1]
        if tag == 'quote' and node.get('display') == 'block':
            return
        if tag in {'figure', 'table', 'exercise', 'solution', 'equation', 'glossary', 'footnote'}:
            return
        if tag == 'para':
            yield ''.join(node.itertext()), listed
            return
        for child in node:
            yield from walk(child, listed or tag == 'list')

    yield from walk(doc.find('{*}content'))


def units(group, path, text):
    if group == 'cognitive-biases':
        entries = json.loads(text[text.index('{'):text.rindex('}') + 1])
        for key in sorted(entries, key=order):
            d = entries[key]
            yield path + '#' + key, [(v, False) for v in
                                     (d['definition'], *d['examples'], d['application'], d['debiasing'])]
    elif group == 'apod-grid':
        entries = json.loads(text)
        for key in sorted(entries, key=order):
            yield path + '#' + key, [(entries[key]['explanation'], False)]
    elif group == 'textbooks':
        # Mathigon uses double brackets for answer widgets, not wiki aliases.
        yield path, markdown(re.sub(r'\[\[[^\]\n]*\]\]', ' ', text))
    elif group in ('elife-article-xml', 'osbooks-psychology'):
        yield path, paragraphs_xml(text, group == 'elife-article-xml')
    else:
        yield path, markdown(text)


def sentences(paragraphs):
    for raw, listed in paragraphs:
        value = ' '.join(html.unescape(raw).split()).replace('’', "'")
        # Omit bibliographic entries before deleting the year and URL.
        if re.match(r"^[A-Z][\w'’\-]+,\s+(?:[A-Z]\.\s*)+", value) and re.search(r'\(\d{4}[a-z]?\)', value):
            continue
        if re.match(r'^(?:DOI|PMID|URL|Authors?|Journal|Language|Published|Citation|Year):', value, re.I):
            continue
        value = re.sub(r'https?://\S+|www\.\S+|\{[^{}]*\}|\[[^\]]*@[^\]]*\]', ' ', value)
        value = re.sub(r'\([^()]*\b(?:19|20)\d\d[a-z]?\b[^()]*\)', ' ', value)
        value = re.sub(r'\b(?:e\.g|i\.e|et al|Mr|Ms|Dr|Prof|Fig|U\.S|vs|etc)\.',
                       lambda m: m[0].replace('.', ''), value)
        value = re.sub(r'\b\d+(?:st|nd|rd|th)\b', ' ', value, flags=re.I)
        value = re.sub(r'\b([A-Z])\.(?=\s+[A-Z])', r'\1', value)
        for s in SPLIT.split(value):
            if not re.search(r'[.!?][”"\'\])]*$', s.strip()):
                continue
            words = WORD.findall(s)
            if len(words) >= 3:
                yield words, listed, '?' in s


def passage(sent, limit=150, variant='main'):
    ws = []
    n = 0
    for words, listed, question in sent:
        if (variant == 'no_lists' and listed) or (variant == 'no_questions' and question):
            continue
        n += 1
        ws.extend(words)
        if limit and len(ws) >= limit:
            break
    if not n:
        return None
    w = len(ws)
    syl = sum(syllables(t) for t in ws)
    letters = sum(len(t.replace("'", '')) for t in ws)
    return {'words': w, 'sentences': n, 'syllables': syl, 'letters': letters,
            'oov': sum(t.lower() not in LEX for t in ws), 'long': sum(len(t.replace("'", '')) >= 7 for t in ws),
            'fre': 206.835 - 1.015 * w / n - 84.6 * syl / w,
            'ari': 4.71 * letters / w + 0.5 * w / n - 21.43}


def score(sent):
    d = passage(sent)
    if not d or d['words'] < 100 or d['sentences'] < 4:
        return None
    for key, limit in [('short', 100), ('extended', 300), ('whole', None),
                       ('no_lists', 150), ('no_questions', 150)]:
        other = passage(sent, limit, key)
        d[key] = other['fre'] if other and other['words'] >= 100 and other['sentences'] >= 4 else None
    return d


def rows_for(cache, manifest):
    load_dictionary(source(cache, *manifest['cmudict'][0]))
    rows = []
    for group, title in NAMES.items():
        count = 0
        for args in manifest[group]:
            for key, paras in units(group, args[3], source(cache, *args)):
                entry = score(list(sentences(paras)))
                if entry:
                    count += 1
                    rows.append(dict(project=title, item=key, sequence=count, **entry))
                if count == 20:
                    break
            if count == 20:
                break
    return rows


def internal():
    versions = {commit: wiki(commit) for commit in (START, BEFORE, NOW)}
    values = []
    main = []
    seq = 0
    for key, text in sorted(versions[NOW].items(), key=lambda kv: order(kv[0])):
        if 'document_status: active' not in text.split('---', 2)[1]:
            continue
        role = re.search(r'(?m)^page_role: (.*)$', text)[1].strip()
        scores = {}
        for label, pages in versions.items():
            scores[label] = score(list(sentences(markdown(pages.get(key, '')))))
        last = scores[NOW]
        if last and role == 'explanation':
            seq += 1
            if seq <= 20:
                main.append(dict(project=BWB, item=key, sequence=seq, **last))
        values.append(dict(item=key, role=role, **{k[:7]: v['fre'] if v else None
                                                  for k, v in scores.items()}))
    return main, values


def rank(means, higher=True):
    return 1 + sum((v > means[BWB] if higher else v < means[BWB]) for v in means.values())


def result(rows):
    groups = collections.defaultdict(list)
    for row in rows:
        groups[row['project']].append(row)
    metrics = ('fre', 'short', 'extended', 'whole', 'no_lists', 'no_questions', 'ari')
    summary = []
    for project, rs in groups.items():
        median = lambda f: stat.median(f(x) for x in rs)
        line = dict(project=project, n=len(rs), words=sum(r['words'] for r in rs),
                    sentence=median(lambda d: d['words']/d['sentences']),
                    syllable=median(lambda d: d['syllables']/d['words']),
                    long_pct=median(lambda d: 100*d['long']/d['words']),
                    oov_pct=100*sum(r['oov'] for r in rs)/sum(r['words'] for r in rs))
        for metric in metrics:
            vs = [d[metric] for d in rs if d[metric] is not None]
            line[metric] = stat.median(vs) if vs else None
            line[metric + '_n'] = len(vs)
        summary.append(line)
    summary.sort(key=lambda d: -d['fre'])
    for key in metrics:
        ranks = {d['project']: d[key] for d in summary if d[key] is not None}
        print(key, rank(ranks, key != 'ari'), '/', len(ranks), round(ranks[BWB], 3))
    for line in summary:
        print(line['project'], line['n'], round(line['fre'], 2), round(line['sentence'], 2),
              round(line['syllable'], 3), round(line['oov_pct'], 2))
    samples = {k: [d['fre'] for d in v] for k, v in groups.items()}
    rng = random.Random(20261215)
    hist = collections.Counter()
    for _ in range(10000):
        med = {k: stat.median(rng.choices(v, k=len(v))) for k, v in samples.items()}
        hist[rank(med)] += 1
    print('Bootstrap', sorted(hist.items()))
    leave = collections.Counter()
    base = {k: stat.median(v) for k, v in samples.items()}
    for k, v in samples.items():
        for i in range(len(v)):
            leave[rank({**base, k: stat.median(v[:i] + v[i+1:])})] += 1
    print('Leave one out', sorted(leave.items()))
    print('Median FRE for first three units',
          {k: round(stat.median(v[:3]), 2) for k, v in samples.items()})
    print('First 12 per project', rank({k: stat.median(v[:12]) for k, v in samples.items()}))
    general = {k: v for k, v in base.items() if k not in {
        'OpenStax Psychology', 'Answering Questions with Data', 'Statistical Thinking'}}
    print('Excluding three university textbooks', rank(general), '/', len(general))
    return summary


def pairs(values, rows):
    a, b, c = [x[:7] for x in (START, BEFORE, NOW)]
    for role in (None, 'explanation', 'source-summary'):
        pool = [v for v in values if role is None or role == v['role']]
        vals = [v[c] for v in pool if v[c] is not None]
        medians = {s['project']: s['fre'] for s in rows}
        medians[BWB] = stat.median(vals)
        print(role, 'eligible', len(vals), '/', len(pool), 'median', round(medians[BWB], 3),
              'rank if substituted', rank(medians))
        vs = [v for v in pool if all(v[k] is not None for k in (a, b, c))]
        print('Matched', len(vs), [round(stat.median(v[k] for v in vs), 3) for k in (a,b,c)],
              'median paired changes and positive counts',
              [(round(stat.median(v[c]-v[k] for v in vs), 3), sum(v[c] > v[k] for v in vs))
               for k in (a,b)])


def save(path, rows):
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k: (round(v, 6) if isinstance(v, float) else v) for k, v in row.items()})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--cache', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    manifest = json.loads((HERE/'sources.json').read_text('utf-8'))
    rows = rows_for(args.cache, manifest)
    bwb, values = internal()
    rows.extend(bwb)
    summary = result(rows)
    pairs(values, summary)
    args.out.mkdir(parents=True, exist_ok=True)
    save(args.out/'passages.csv', rows)
    save(args.out/'projects.csv', summary)
    save(args.out/'wiki.csv', values)


if __name__ == '__main__':
    main()
