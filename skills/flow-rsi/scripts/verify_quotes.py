#!/usr/bin/env python3
"""Check that every quoted sentence in a markdown section appears in the source corpus.

Quotes are text inside 「」 (or another pair via --open/--close). Punctuation and
whitespace are ignored; "……" "…" "／" split a quote into parts that must all appear
in order without overlap in the same source file. Prints one line per quote that no source contains, with the
longest fragment that was found, so a compressed paraphrase is easy to spot.

  python3 verify_quotes.py --target index.md --from "## 跨周" --to "未升格" \
      --corpus "weekly/*.md" --corpus "raw/**/*.md"
"""
import argparse, glob, json, re, sys

# Keep signs and decimal points when removing prose punctuation.
NOISE = r'[\s，,。、…·*「」“”"!！?？~～／/:：;；()（）\[\]【】—]|[.+-](?!\s*\d)'


def norm(s):
    return re.sub(NOISE, '', s)


def in_order(source, parts):
    cursor = 0
    for part in parts:
        # An ellipsis must not turn the tail of -5%, 1.5% or 15% into 5%.
        left = r"(?<![\d.+-])" if part[0].isdigit() else ""
        right = r"(?!\d|\.\d)" if part[-1].isdigit() else ""
        match = re.compile(left + re.escape(part) + right).search(source, cursor)
        if match is None:
            return False
        start = match.start()
        cursor = start + len(part)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--target', required=True)
    ap.add_argument('--from', dest='start', help='section starts at the first line containing this text')
    ap.add_argument('--to', dest='end', help='section ends before the first later line containing this text')
    ap.add_argument('--corpus', action='append', required=True, help='glob, repeatable; ** allowed')
    ap.add_argument('--open', default='「')
    ap.add_argument('--close', default='」')
    ap.add_argument('--min', type=int, default=3, help='ignore quotes shorter than this')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()

    text = open(a.target, encoding='utf-8').read()
    if a.start:
        i = text.find(a.start)
        if i < 0:
            sys.exit(f'--from not found: {a.start}')
        text = text[i:]
    if a.end:
        j = text.find(a.end, 1)
        if j < 0:
            sys.exit(f'--to not found: {a.end}')
        text = text[:j]

    files = sorted({f for g in a.corpus for f in glob.glob(g, recursive=True)})
    if not files:
        sys.exit('corpus is empty')
    srcs = {f: norm(open(f, encoding='utf-8', errors='ignore').read()) for f in files}

    pat = re.escape(a.open) + r'([^' + re.escape(a.close) + r']{%d,})' % a.min + re.escape(a.close)
    quotes = sorted(set(re.findall(pat, text)))
    misses = []
    for q in quotes:
        parts = [norm(p) for p in re.split('……|…|／', q) if norm(p)]
        if not parts or any(in_order(s, parts) for s in srcs.values()):
            continue
        whole, best = norm(q), ''
        for L in range(len(whole), 3, -1):
            for k in range(len(whole) - L + 1):
                if any(whole[k:k + L] in s for s in srcs.values()):
                    best = whole[k:k + L]
                    break
            if best:
                break
        misses.append({'quote': q, 'longest_found': best})

    if a.json:
        print(json.dumps({'quotes': len(quotes), 'sources': len(files), 'misses': misses}, ensure_ascii=False, indent=1))
    else:
        print(f'{len(quotes)} quotes, {len(files)} sources, {len(misses)} not found verbatim')
        for m in misses:
            print(f"  MISS 「{m['quote']}」  longest found: {m['longest_found'] or '-'}")
    sys.exit(1 if misses else 0)


if __name__ == '__main__':
    main()
