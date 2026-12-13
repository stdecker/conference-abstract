# conference-abstract

A Claude skill for conference abstracts: fitting a society's hard limit, surviving review, and building the poster or talk afterward.

An abstract is a different object from a paper in ways that cause most of the trouble. It has a limit enforced by a form that will not accept one character over. It is usually submitted months before the data are final. It is scored in about ninety seconds by a reviewer working through dozens. And submitting it can affect what a journal will later consider.

## What it does

1. Fetches the society's live call for abstracts and records the requirements, because limits, categories and policies change yearly and the submission form is the final authority.
2. Asks the two questions that can disqualify the work before any drafting: whether enough data will exist by the deadline, and whether submitting costs anything with the target journal or a second meeting.
3. Picks the category deliberately, since it decides the reviewer pool and a solid abstract sent to the wrong panel scores badly.
4. Drafts Results first and the Title last, so that the cuts the limit forces come out of the least load-bearing part.
5. Measures, cuts, measures again.
6. Reports pass or fail against every captured requirement.
7. Turns an accepted abstract into a poster or a talk, which are built from it rather than by pasting it in.

## The counting problem

The single most misunderstood number in a call for abstracts is the limit, because societies variously count characters including spaces, characters excluding spaces, or words — and variously include or exclude the title, author list, headings and table text. A 2,000-character limit that includes the title is a different brief from one that doesn't.

`scripts/abstract_count.py` reports all three units at once and lets you switch each inclusion rule on or off:

```bash
python scripts/abstract_count.py abstract.md --limit 2000 --unit chars --include-title
python scripts/abstract_count.py abstract.md --limit 300 --unit words --no-headings
```

It recognizes sections from Markdown headings or from the `**Methods:**` style abstracts are usually drafted in, gives per-section counts so you can see where the length is, says how much to cut, and flags abbreviations used without a definition in parentheses. Author initials are excluded from that check. Standard library only.

It is still an estimate of what the portal will count. The skill says to paste into the real form before the deadline rather than on it.

## Contents

- `SKILL.md`
- `scripts/abstract_count.py` — the counter described above
- `references/requirements-template.md` — a form for capturing a society's call: the limit and what counts toward it, structure, deadlines and late-breaking rounds, categories, the prior-publication and encore policies, required attestations, and the poster and talk specifications for after acceptance

## Requirements

- Python 3 for the counter
- Web access or a browser, to fetch the call for abstracts
- `pub-figure` for poster figures, `deck-prep` for talk slides, `docx` where a society wants Word
- Companion skills, not bundled: `lgtm`, `beep-boop-not`

## Status

Script tested on structured, unstructured and over-limit abstracts, and on a missing file. The skill itself has not been run against a real call for abstracts.

## License

Copyright (C) 2026 Stephen Decker

Licensed under the GNU General Public License v3.0. See [LICENSE](LICENSE).

You may use, modify and redistribute this, including commercially. Derivative
works must carry the same license and keep this notice, so the credit and the
freedoms travel together.
