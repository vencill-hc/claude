---
name: pr-body
model: opus
description: "Use when drafting or revising a pull request description or title: 'write the PR body', 'draft the PR description', a finished branch needs its PR opened, or a body already live on GitHub needs editing. Not for review comments, commit messages, or general prose (editorialize governs those)."
---

# PR body

The body carries the review: what changed, why, and what moved. Reviewers read it once, next to the diff; everything else lives in the commits, CI, and the workpod thread. This skill owns the form. The sentences inside it still go through editorialize (tell scan, then a light voice glaze), and the register is the abstract end of that skill's dial: voice lives in verb choice and at most one dry aside.

A body she has already touched on GitHub is edited surgically from the live text (`gh pr view --json body`), never regenerated.

Characters follow the typography skill: curly quotes, real dashes and ellipses, one space after a sentence, real symbols. Identifiers, commands, paths and values stay in code spans, where straight quotes are syntax rather than prose. That skill's `scripts/typo-check.py` reports the character habits with line numbers when a second look is wanted; it never rewrites.

## The title

`[TICKET-n] Title Case Description`: the ticket in square brackets first, then a title-case noun phrase naming the change, no conventional-commit prefix, no trailing ticket or parenthetical. `[DAT-68] Headcount Vote for Allowlisted Organizations`, not `feat(label): headcount vote for allowlisted organizations (DAT-68)`. Commit messages keep their own convention; the title is the reviewer-facing name (ruled 2026-09-22 on #602). Two tickets join with a slash inside one bracket, `[SUP-420/SUP-539]`. A docs or tooling PR with no ticket takes `[DOCS]` in the brackets instead of opening one (ruled 2026-11-13).

## The skeleton, in order

Headers are part of the form: `### Summary` (opening, causes, class table, total), `### Impact` (the collapsed per-row table when there is one), `### Notes` (named movements, exclusions), then `---` and a `Tags:` line. Skip a header whose section is empty.

1. Opening paragraph, with an explicit subject ("This PR removes…", never a verb-first fragment): what this PR is and why now (what it's staged ahead of, what it unblocks). This is narrative's only slot in the body. One word of orientation for readers outside the project beats a sentence of it.
2. Root causes, numbered, when there is more than one. Example sets stack as bullets under their cause, never serial parentheticals.
3. The change table: the inventory, one field per row. When the delta is measured, an impact column (rows moved, latency, cost) on every row.
4. The total, with its decomposition as bullets.
5. Movements worth calling out by name: consequences a reviewer would want flagged, each carrying a fact the table does not (the largest single flip, a precedence the table already claimed). Any commit that is not the PR's headline (a perf change in a labeling PR, a refactor beside a fix) gets one sentence here on why it is in this PR at all; a surprise in the diff with no sentence in the body draws "what exactly does this do" (#608). The reviewer's other recurring asks are in `pr-code-review/references/reviewer-taste.md`; read it before the draft.
6. Footer: `---`, then `Tags: SUP-420/SUP-539`, then provenance lines. Ticket ids are citations, never the headline.

Sections that don't apply to a given PR are skipped, not padded; a feature PR may have no root causes and no measured delta, and its skeleton collapses to opening, table, footer.

Footnotes (`[^1]`, GitHub renders them) are the home for a verified caveat that would otherwise be a parenthetical sentence: the marker rides on the number, the explanation sits above the footer. She likes a good footnote. One topic per footnote: a footnote covering two things (why rows are zero AND where the numbers came from) gets split, each marker on the sentence or table cell it explains. Footnotes are ancillary depth only, never the place for a claim the body needs. Unfamiliar proper nouns (a vendor category like `Tizen`) get a context clue where first introduced.

For a mapping/labeling PR the collapsed per-row impact table carries a "Why removed" (or "Why added") column: one short reason per row, the Opus judge's one-line rationale by default, her own note prefixed `VV:` when she wrote one. Reviewers read the reason next to the number.

Numbers appear once. Summing or decomposing the table is not repetition; re-narrating the same figures in different phrasing is, and a re-presentation that is vaguely or subtly different from the first makes the body harder to read, not more persuasive.

## What gets cut

The test for process content: does it scope what the reviewer reviews, or assure them the work was done diligently? Scoping stays ("re-applies #123 on main; the dedup commits stay with #99"). Assurance goes: measurement methodology, commit hygiene, test discipline, "nothing here touches the schemas". Methodology earns a place only when it is itself the code under review.

Also cut:

- How the candidate list was produced. LLM judges, confidence tiers, fleet passes, "kept after review" lists: all process. The reviewer needs to know a human ruled each row, nothing about the funnel before it.
- Hedging. Genuine uncertainty about code performance is called out directly, or fixed before the review phase. A precision caveat that changes no decision compresses to notation: "~10.26%", not a parenthetical sentence about double-counting.
- Parentheticals not important enough to be a main-text sentence. A short "e.g." aside is fine; examples that break the flow of the prose become bullets, charts, or supporting figures.
- Interpretation paragraphs that re-narrate the table. If a paragraph adds no fact the table lacks, it goes.
- Generic coinage verbs on results. "Reads" meaning "is labeled" is always wrong; results get plain verbs. Coinage close to literal survives ("`pr` reads principal, propietario, profesor", describing a matcher).

## Provenance

In-body numbers need no methodology sentence. This is the PR carve-out from editorialize's standalone test, which governs documents an audience reads cold. The line that cannot be crossed: a number in the table is a measurement. If it is a guess or a draft, it does not go in the table.

The workpod is her private notebook, not a shared reference: never cite it in a body, name a thread, or point reviewers at files inside it (ruled 2026-09-01, extracted from her edit direction on #569). Numbers stand on their own; anything a reviewer must be able to reach lives in the repo, the PR, or the ticket. The workpod copy of a draft is staging, and its pointers get stripped before upload.

## Footer conventions

The 🤖 generated-with line and the 🦋 revised-by line are provenance markers, exempt from the no-emoji rule; hygiene never overrides disclosure. Keeping the 🤖 line is the author's call, made explicitly.

## References

- references/dat-55-pr550.md: the newer calibration pair (2026-08-25). Section headers, the LLM-process cut, explicit-subject openers. Wins ties with sup-420.
- references/sup-420.md: the calibration pair. A real draft, her edit of it, and the rulings extracted from the diff. When a judgment here feels ambiguous, this file is the tiebreak.
- references/worked-example.md: a fictionalized body through the editorialize passes; shows the pass-effort distribution typical of house-structured artifacts (humanize near zero, editorial heavy, voice two phrases).
