#!/usr/bin/env python3
"""Convert part N.csv files in the project root to JSON for the vocabulary app."""

import csv
import json
import re
from pathlib import Path

POS_WORDS = {'verb', 'noun', 'adjective', 'adverb', 'phrase', 'preposition',
             'conjunction', 'pronoun', 'article', 'idiom', 'expression'}


def clean_fields(word: str, ipa: str, pos: str) -> tuple:
    """Fix malformed CSV rows where IPA/POS are merged into adjacent fields."""

    # Case 1: IPA (and maybe POS) are embedded in the word field
    # e.g. "reconstruct/ˌriːkənˈstrʌkt/" or "figure out/ˈfɪɡjər aʊt/phrase"
    if '/' in word:
        slash_idx = word.index('/')
        word_part = word[:slash_idx].strip()
        rest = word[slash_idx:]
        m = re.match(r'(/[^/]+/)(\w+)?$', rest)
        if m:
            if not ipa:
                ipa = m.group(1)
            if not pos and m.group(2):
                cand = m.group(2).lower()
                if cand in POS_WORDS:
                    pos = cand
        elif not ipa:
            ipa = rest
        word = word_part

    # Case 2: IPA field ends with "/pos" e.g. "/dɪˈstrʌkt/verb"
    if ipa and not pos:
        m = re.match(r'^(/[^/]+/)(\w+)$', ipa)
        if m:
            cand = m.group(2).lower()
            if cand in POS_WORDS:
                ipa = m.group(1)
                pos = cand

    # Case 3: IPA has POS appended without closing slash e.g. "/ˈeksɪkjuːtverb"
    if ipa and not pos:
        for pw in sorted(POS_WORDS, key=len, reverse=True):
            if ipa.lower().endswith(pw):
                ipa_part = ipa[:-len(pw)].rstrip()
                if ipa_part.startswith('/'):
                    if not ipa_part.endswith('/'):
                        ipa_part += '/'
                    pos = pw
                    ipa = ipa_part
                    break

    return word.strip(), ipa.strip(), pos.strip()


def parse_csv(path: Path) -> list:
    words = []
    with open(path, encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            word, ipa, pos = clean_fields(
                row.get('word', ''),
                row.get('ipa', ''),
                row.get('partOfSpeech', ''),
            )
            if not word:
                continue
            words.append({
                'order': int(row.get('order') or 0),
                'word': word,
                'ipa': ipa,
                'partOfSpeech': pos,
                'meaning': row.get('meaning', '').strip(),
                'vietnameseMeaning': row.get('vietnameseMeaning', '').strip(),
                'example': row.get('example', '').strip(),
                'exampleTranslation': row.get('exampleTranslation', '').strip(),
            })
    return words


def main():
    root = Path(__file__).resolve().parent.parent
    csv_dir = root / 'csv'
    out_dir = root / 'docs' / 'data'
    out_dir.mkdir(parents=True, exist_ok=True)

    parts = []
    for csv_file in sorted(csv_dir.glob('part *.csv')):
        m = re.search(r'(\d+)', csv_file.stem)
        if not m:
            continue
        num = int(m.group(1))
        words = parse_csv(csv_file)

        out = out_dir / f'part{num}.json'
        out.write_text(
            json.dumps({'part': num, 'words': words}, ensure_ascii=False, indent=2),
            encoding='utf-8',
        )
        parts.append({'part': num, 'file': f'data/part{num}.json', 'count': len(words)})
        print(f'  {csv_file.name} -> {out.name} ({len(words)} words)')

    (out_dir / 'manifest.json').write_text(
        json.dumps({'parts': sorted(parts, key=lambda x: x['part'])}, ensure_ascii=False, indent=2),
        encoding='utf-8',
    )
    print(f'  manifest.json: {len(parts)} part(s)')


if __name__ == '__main__':
    main()
