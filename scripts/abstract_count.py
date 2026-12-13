#!/usr/bin/env python3
"""Count a conference abstract the way a society's submission form counts it.

Societies differ in whether they count characters or words, whether spaces
count, and whether the title, author list and headings count toward the limit.
Guessing wrong means a form that rejects the text on the deadline, so this
reports each variant rather than one number.

Reads Markdown or plain text. Sections are recognized from Markdown headings
(## Methods) or from a bold or plain label on its own line followed by a colon
(**Methods:** or Methods:), which is how abstracts are usually drafted.

Usage:
    python abstract_count.py abstract.md
    python abstract_count.py abstract.md --limit 2000 --unit chars --include-title
    python abstract_count.py abstract.md --limit 300 --unit words --no-headings

Standard library only.
"""
import argparse
import os
import re
import sys

SECTION_WORDS = ("introduction", "purpose", "background", "objective", "aim", "aims",
                 "methods", "method", "materials and methods", "results", "conclusion",
                 "conclusions", "discussion", "summary", "significance")


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def is_heading(line):
    """Return the heading's label, or None. Handles '## X', '**X:**' and 'X:'."""
    s = line.strip()
    if not s:
        return None
    m = re.match(r"^#{1,6}\s+(.{1,60})$", s)
    if m:
        return m.group(1).strip().rstrip(":").strip()
    # **Methods:** or __Methods:__ alone on a line, or with text after it
    m = re.match(r"^(?:\*\*|__)\s*([A-Za-z][A-Za-z /&-]{1,40}?)\s*:?\s*(?:\*\*|__)\s*:?\s*(.*)$", s)
    if m and m.group(1).strip().lower() in SECTION_WORDS:
        return m.group(1).strip()
    # Plain 'Methods:' at the start of a line
    m = re.match(r"^([A-Za-z][A-Za-z /&-]{1,40}?)\s*:\s+\S", s)
    if m and m.group(1).strip().lower() in SECTION_WORDS:
        return m.group(1).strip()
    return None


def heading_remainder(line):
    """Text that follows an inline heading label on the same line."""
    s = line.strip()
    m = re.match(r"^(?:\*\*|__)\s*[A-Za-z][A-Za-z /&-]{1,40}?\s*:?\s*(?:\*\*|__)\s*:?\s*(.*)$", s)
    if m:
        return m.group(1).strip()
    m = re.match(r"^[A-Za-z][A-Za-z /&-]{1,40}?\s*:\s+(\S.*)$", s)
    if m:
        return m.group(1).strip()
    return ""


def strip_markup(text):
    """Remove Markdown emphasis and link syntax so counts reflect submitted text."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"(\*\*|__|\*|_|`)", "", text)
    return text


def words(text):
    return len([w for w in re.split(r"\s+", text.strip()) if w])


def parse(path):
    """Split into (title, author_line, sections) where sections is a list of pairs."""
    lines = read_text(path).splitlines()
    title, authors = "", ""
    sections, current, body = [], None, []

    # A level-1 heading or the first non-empty line is the title.
    idx = 0
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    if idx < len(lines):
        first = lines[idx].strip()
        if first.startswith("# ") or not is_heading(first):
            title = re.sub(r"^#\s+", "", first).strip()
            idx += 1
            # An author line directly under the title, if it looks like one.
            j = idx
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines):
                cand = lines[j].strip()
                if cand and not is_heading(cand) and re.search(r"[,;]|\d\s*$|\bet al\b", cand) \
                        and words(cand) <= 60 and not cand.endswith("."):
                    authors = cand
                    idx = j + 1

    for line in lines[idx:]:
        h = is_heading(line)
        if h:
            if current is not None or body:
                sections.append((current or "(untitled)", "\n".join(body).strip()))
            current, body = h, []
            rest = heading_remainder(line)
            if rest:
                body.append(rest)
        else:
            body.append(line)
    if current is not None or body:
        sections.append((current or "(untitled)", "\n".join(body).strip()))

    sections = [(n, t) for n, t in sections if t or n != "(untitled)"]
    return title, authors, sections


def undefined_abbreviations(text):
    """All-caps tokens never introduced as 'Full Phrase (ABC)'."""
    defined = set(re.findall(r"\(([A-Z][A-Za-z0-9/-]{1,9})\)", text))
    used = re.findall(r"\b([A-Z]{2,}[0-9]*)\b", text)
    allow = {"DNA", "RNA", "ATP", "ADP", "NAD", "NADH", "PCR", "MRI", "CT", "BMI",
             "SD", "SEM", "CI", "ANOVA", "SE", "US", "USA", "WHO", "NIH", "FDA", "IRB"}
    out = []
    for tok in used:
        if tok in defined or tok in allow or tok in out:
            continue
        out.append(tok)
    return out


def main():
    ap = argparse.ArgumentParser(description="Count a conference abstract against a society's limit.")
    ap.add_argument("path")
    ap.add_argument("--limit", type=int, default=None, help="the society's limit")
    ap.add_argument("--unit", choices=["chars", "chars-nospace", "words"], default="chars",
                    help="how the society counts (default: chars, including spaces)")
    ap.add_argument("--include-title", action="store_true", help="title counts toward the limit")
    ap.add_argument("--include-authors", action="store_true", help="author list counts toward the limit")
    ap.add_argument("--no-headings", action="store_true", help="headings do NOT count toward the limit")
    args = ap.parse_args()

    if not os.path.isfile(args.path):
        print("No such file: %s" % args.path)
        return 2

    title, authors, sections = parse(args.path)

    counted = []
    if args.include_title and title:
        counted.append(title)
    if args.include_authors and authors:
        counted.append(authors)
    for name, text in sections:
        if not args.no_headings and name != "(untitled)":
            counted.append(name + ":")
        counted.append(text)
    body = strip_markup(" ".join(p for p in counted if p).strip())
    body = re.sub(r"\s+", " ", body)

    # The author line is excluded: initials there are not abbreviations.
    full = strip_markup(" ".join([title] + [t for _, t in sections]))

    print("FILE      %s" % os.path.basename(args.path))
    if title:
        print("TITLE     %s" % title)
        print("          %d chars, %d words" % (len(title), words(title)))
    if authors:
        print("AUTHORS   %d chars" % len(authors))
    print()

    print("SECTIONS")
    if not sections:
        print("  (none recognized - counted as one block)")
    for name, text in sections:
        t = re.sub(r"\s+", " ", strip_markup(text)).strip()
        print("  %-16s %5d chars  %4d words" % (name[:16], len(t), words(t)))
    print()

    print("COUNTED TOWARD THE LIMIT  (title=%s, authors=%s, headings=%s)" % (
        "in" if args.include_title else "out",
        "in" if args.include_authors else "out",
        "out" if args.no_headings else "in"))
    print("  characters incl. spaces   %d" % len(body))
    print("  characters excl. spaces   %d" % len(body.replace(" ", "")))
    print("  words                     %d" % words(body))

    if args.limit:
        actual = {"chars": len(body),
                  "chars-nospace": len(body.replace(" ", "")),
                  "words": words(body)}[args.unit]
        over = actual - args.limit
        print()
        if over > 0:
            pct = 100.0 * over / args.limit
            print("  OVER the %d-%s limit by %d (%.1f%%). Cut at least %d %s."
                  % (args.limit, args.unit, over, pct, over, args.unit))
        else:
            print("  Within the %d-%s limit, %d to spare." % (args.limit, args.unit, -over))

    undef = undefined_abbreviations(full)
    if undef:
        print()
        print("ABBREVIATIONS used without a definition in parentheses:")
        print("  " + ", ".join(undef))
        print("  Define at first use or cut. Common ones are not listed.")

    print()
    print("Counts here are an estimate of the portal's. Paste into the real form")
    print("before the deadline, because portals differ in what they count.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
