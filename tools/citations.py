#!/usr/bin/env python3
"""Propose star ratings for the Essentials volume of a book of the series.

Usage: python3 tools/citations.py PATH/TO/BOOK-REPO [OUT.tsv]

Reads book/chapters/*.tex, book/solutions/*.tex and the chapter .aux files
(build the book first), and writes one line per labelled result:

    number  label  environment  title  cites  solution_cites  chapters  stars

where `cites` counts the references to the label in the book chapters,
`solution_cites` those in the solutions, and `chapters` the number of
distinct chapters that cite it. The proposed stars (0-3) are only a
starting point, to be adjusted by hand:

    3  cited in 3 or more chapters, or 8 or more times in all
    2  cited 3 to 7 times
    1  cited once or twice
    0  never cited
Definitions get at least 2 stars when they are cited at all.
"""
import collections
import glob
import os
import re
import sys

ENVS = "definition|theorem|proposition|lemma|corollary|example|remark"


def main():
    root = sys.argv[1]
    out = open(sys.argv[2], "w") if len(sys.argv) > 2 else sys.stdout
    num = {}
    for aux in glob.glob(os.path.join(root, "book", "**", "*.aux"), recursive=True):
        text = open(aux, errors="ignore").read()
        for m in re.finditer(r"\\newlabel\{([^}@]+)\}\{\{([^}]*)\}", text):
            num[m.group(1)] = m.group(2)
    chapters = sorted(glob.glob(os.path.join(root, "book", "chapters", "*.tex")))
    solutions = glob.glob(os.path.join(root, "book", "solutions", "*.tex"))
    cites, solcites = collections.Counter(), collections.Counter()
    where = collections.defaultdict(set)
    ref = re.compile(r"\\(?:[cC]ref|ref\*?|eqref|pageref)\{([^}]*)\}")
    for path in chapters + solutions:
        for m in ref.finditer(open(path).read()):
            for label in m.group(1).split(","):
                label = label.strip()
                if path in solutions:
                    solcites[label] += 1
                else:
                    cites[label] += 1
                    where[label].add(os.path.basename(path)[:2])
    item = re.compile(r"\\begin\{(" + ENVS + r")\}(\[[^\]]*\])?\s*"
                      r"\\label\{([^}]*)\}", re.S)
    print("number\tlabel\tenvironment\ttitle\tcites\tsolution_cites"
          "\tchapters\tstars", file=out)
    for path in chapters:
        for m in item.finditer(open(path).read()):
            env, title, label = m.group(1), (m.group(2) or "")[1:-1], m.group(3)
            c, s, w = cites[label], solcites[label], len(where[label])
            total = c + s
            stars = (3 if w >= 3 or total >= 8 else 2 if total >= 3
                     else 1 if total >= 1 else 0)
            if env == "definition" and total:
                stars = max(stars, 2)
            print(f"{num.get(label, '?')}\t{label}\t{env}\t{title}\t{c}\t{s}"
                  f"\t{w}\t{stars}", file=out)


if __name__ == "__main__":
    main()
