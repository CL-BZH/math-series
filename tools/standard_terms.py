#!/usr/bin/env python3
"""Compare the stars of an Essentials volume with how standard each result
is in reference texts.

Usage:
  python3 tools/standard_terms.py TOPIC TEXT_DIR [TEXT_DIR ...]
          [--essentials BOOK_REPO/book/essentials] [--min 2]

TOPIC names a module of tools/terms/ (for example measure_theory). Each
TEXT_DIR holds reference books as plain text (pdftotext -layout), English
or French. The module splits the topic into domains (for measure theory:
measure and integration; probability), each with a marker; a text counts
for a domain only if it matches the marker often enough, so whole
directories of books on many subjects can be given.

For each result of the module, the script counts, among the texts of its
domain, those that name it at least --min times (default 2, to ignore a
single index or bibliography entry). The share of texts that name a result measures how standard it
is; the counts are rough, as they depend on wording and text extraction.
With --essentials, it reads the stars of the box with the matching book
label and flags the disagreements:

  3 stars but named in fewer than a quarter of the texts   (specialised?)
  0-1 star but named in more than half of the texts        (under-rated?)
  standard (more than half) but absent from the book       (gap?)

The flags are prompts for judgement, not rules: a result the book builds
on keeps its stars even if few texts name it.
"""
import argparse
import glob
import importlib
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "terms"))


def language(text):
    en = len(re.findall(r"\bthe\b", text[:200000]))
    fr = len(re.findall(r"\b(les|des|est)\b", text[:200000]))
    return "en" if en > fr else "fr"


def stars(essentials):
    found = {}
    pat = re.compile(r"\\begin\{ess(?:def|thm|ex|proof)\}\[(\d)\]\{(?:[^{}]|\{[^{}]*\})*\}"
                     r"\s*\{([^}]*)\}")
    for path in glob.glob(os.path.join(essentials, "*.tex")):
        for m in pat.finditer(open(path).read()):
            label = m.group(2).strip()
            if label:
                found[label] = max(found.get(label, 0), int(m.group(1)))
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("topic")
    ap.add_argument("dirs", nargs="+")
    ap.add_argument("--essentials")
    ap.add_argument("--min", type=int, default=2)
    a = ap.parse_args()
    mod = importlib.import_module(a.topic)
    texts = {}
    domain_of = {dom: set() for dom in mod.DOMAINS}
    for d in a.dirs:
        for path in sorted(glob.glob(os.path.join(d, "*.txt"))):
            t = unicodedata.normalize("NFC",
                                      open(path, errors="ignore").read().lower())
            name = os.path.basename(path)[:-4][:40]
            for dom, (marker, k) in mod.DOMAINS.items():
                if len(re.findall(marker, t)) >= k:
                    domain_of[dom].add(name)
                    texts[name] = (language(t), t)
    for dom, names in domain_of.items():
        ne = sum(1 for x in names if texts[x][0] == "en")
        print(f"{dom}: {len(names)} texts ({ne} English, "
              f"{len(names) - ne} French)")
        for x in sorted(names):
            print(f"  [{texts[x][0]}] {x}")
    st = stars(a.essentials) if a.essentials else {}
    print()
    print(f"{'result':48s} {'dom':>4s} {'texts':>7s} {'share':>6s} "
          f"{'en':>3s} {'fr':>3s} {'stars':>5s}  flag")
    rows = []
    for dom, name, label, pat in mod.TERMS:
        pool = domain_of[dom]
        n = len(pool)
        hits = [k for k in pool if len(re.findall(pat, texts[k][1])) >= a.min]
        en = sum(1 for k in hits if texts[k][0] == "en")
        share = len(hits) / n if n else 0
        s = st.get(label) if label else None
        flag = ""
        if not label or (a.essentials and label not in st):
            if share > 0.5:
                flag = "gap?"
        elif s == 3 and share < 0.25:
            flag = "specialised?"
        elif s is not None and s <= 1 and share > 0.5:
            flag = "under-rated?"
        rows.append((share, name, dom[:4], f"{len(hits)}/{n}", en,
                     len(hits) - en, "-" if s is None else str(s), flag))
    for share, name, dom, k, en, fr, s, flag in sorted(rows, reverse=True):
        print(f"{name:48s} {dom:>4s} {k:>7s} {share:6.0%} {en:3d} {fr:3d} "
              f"{s:>5s}  {flag}")


if __name__ == "__main__":
    main()
