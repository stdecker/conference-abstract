---
name: conference-abstract
description: Write a conference abstract that fits a society's hard limit and survives review, then build the poster or talk from it. Handles character and word limits counted the way the society actually counts them, required section headings, category and session selection, disclosures, and the prior-publication rules that disqualify abstracts. Use whenever the user mentions a conference abstract, a call for abstracts, an abstract deadline, a society meeting, a late-breaking or encore submission, a poster or an oral presentation, an abstract character limit, or asks to write up preliminary data for a meeting, cut an abstract to fit, pick a session category, or turn an accepted abstract into a poster or slides.
---

# conference-abstract

Get an abstract into a society's submission portal without it being rejected on a technicality, and get it scored well once a reviewer reads it.

Follow `lgtm` (do what was asked, report objective problems, keep the user's claims as stated) and `beep-boop-not` for the prose.

An abstract is a different object from a paper, and the differences are what trip people up. It has a hard limit enforced by a form that will not accept one character over. It is usually submitted months before the data are final. It is scored in about ninety seconds by a reviewer reading dozens. And submitting it can affect whether a journal will later consider the full paper. So the order of work is: find out the rules, find out whether there is enough data, then write.

## Step 1: Get the actual requirements

Fetch the society's call for abstracts and record what it says. Don't work from last year's rules or from memory — limits, categories and policies change yearly, and the submission form is the final authority.

What to capture, in `references/requirements-template.md` format:

- **The limit, and what counts toward it.** This is the single most important number and the most commonly misunderstood. Societies variously count characters including spaces, characters excluding spaces, or words; and they variously include or exclude the title, author list, headings, table text and references. A 2,000-character limit that includes the title is a different brief from one that doesn't.
- **Required structure.** Many societies mandate headings (Introduction or Purpose, Methods, Results, Conclusions) and reject unstructured text. Some prohibit headings.
- **Title rules**: length, case, whether abbreviations are allowed.
- **Whether tables or figures are permitted**, and how they count against the limit.
- **Categories and sessions**, which decide who reviews it.
- **Deadline with time zone**, and whether there is a late-breaking round later.
- **Prior publication and encore policy** (Step 2).
- **Required attestations**: disclosures, conflicts, funding, ethics approval, trainee award eligibility, presenting author designation.
- **Whether review is blinded**, which changes whether institution and prior work can be named.

If a fetch fails because the site blocks it, open the page in the browser instead. If the requirements genuinely can't be retrieved, say so and name which constraints the draft is therefore unverified against, rather than assuming a plausible limit.

## Step 2: Two questions that can disqualify the work

Both are better asked now than after acceptance.

**Is there enough data?** Most societies require actual results. "Results will be presented" or "data analysis is ongoing" is grounds for rejection at many meetings and scores badly at the rest. If the data won't exist by the deadline, the honest options are a late-breaking submission, a different meeting, or not submitting — say that plainly rather than drafting around the gap. Where results exist but are incomplete, draft with the numbers that are real and bracketed placeholders for the rest, listed at the end.

**Does submitting cost anything later?** Check the society's prior-publication rule against the user's plans, and the target journal's policy on meeting abstracts. Most journals treat a conference abstract as non-prejudicial, but some embargo rules restrict talking about the work before the meeting, and encore presentation of the same data at a second meeting is prohibited by some societies and allowed with disclosure by others. Flag what you find; the decision is the user's.

## Step 3: Pick the category deliberately

The category determines the reviewer pool, and a methodologically solid abstract sent to the wrong panel scores poorly because the reviewers don't recognize what is novel about it. Where two categories could fit, say which reviewers each implies and recommend one. Where the society offers a trainee or early-career award category, check eligibility before defaulting to the general pool.

## Step 4: Draft

Write in this order, because the limit will force cuts and the cuts should come out of the least load-bearing part:

1. **Results** first, as specific numbers with units, group sizes, the comparison and its statistic. This is what gets scored and it is the part that cannot be compressed.
2. **Methods**, compressed to what makes the results interpretable: model or population, n, the key measurement, the comparison and the test. Not a Methods section in miniature.
3. **Conclusion**, one or two sentences, claiming no more than the data support. A conclusion that overreaches is the most common reviewer complaint, and the easiest to fix.
4. **Introduction or Purpose**, one or two sentences: the gap and the question. Written last because its job is to set up findings that now exist on the page.
5. **Title**, last. Specific, within the character limit, no undefined abbreviations. A title stating the finding generally beats one stating the topic, unless the society's style says otherwise.

Then the mechanical rules: define every abbreviation at first use, or cut it; no citations unless the society allows them; no "novel" or "first" unless it has been checked; past tense for what was done and found.

## Step 5: Fit the limit

Measure before cutting, and measure the way the society counts:

```bash
python ~/.claude/skills/conference-abstract/scripts/abstract_count.py <abstract.md> --limit 2000 --unit chars --include-title
```

The script reports total and per-section counts, how far over the limit the text is, and any abbreviation used without definition. Run it again after each round of cuts rather than estimating.

Cut in this order: adjectives and hedges, then Methods detail, then Introduction, then any result that doesn't bear on the conclusion. Protect the numbers. If the only way to fit is to drop a result, say which and why rather than quietly removing it, because that changes what the abstract claims.

Watch for the portal counting differently from the draft. Paste-and-check in the actual form before the deadline, not on the deadline.

## Step 6: Compliance check

Report pass or fail against each captured requirement: limit, structure and headings, title rules, abbreviations defined, tables or figures within allowance, category selected, disclosures and funding present, ethics statement where required, author list and presenting author, prior-publication rule satisfied. Report only the failures, worst first, and say plainly when everything passes.

## Step 7: Hand off

Give the final text, the counts against the limit, the compliance result, the open placeholders, and a short list of what only the user can do: create the portal account, pay the submission fee, designate the presenting author, agree to the terms, and submit. Don't do those.

## After acceptance

The accepted abstract is the spine of both a poster and a talk, and neither should be built by pasting it in.

**Poster.** One claim, visible from two meters. Take the title, the conclusion as a headline finding, and the figures; move the Methods to a short block and cut the Introduction to a sentence. Check the society's dimensions and orientation before any layout work, since these vary and a poster printed to the wrong size is unusable. `pub-figure` handles the figures.

**Talk.** Reverse the abstract's structure: lead with the finding, then how it was shown. Build to the society's time limit at roughly one slide per minute, with the question, the approach, two or three results slides, and the conclusion. Leave the detailed methods for questions. Build the deck itself with `deck-prep`: its conference-talk arc (lightning-talk for flash or data-blitz sessions), the society's speaker instructions recorded as a venue profile, and the abstract's results sentences as the starting headlines.

For either, say what is missing rather than inventing a result that the abstract hedged.
