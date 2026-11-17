# Worked example: HelloSky Hierarchy (2026-10-26 to 2026-10-27)

An explorer page for DU developers: headline numbers on HelloSky's parent/child hierarchy for the 180-company
sample export, then a family-tree explorer over all 12,304 companies, then modeling notes. Eleven versions in one
day, published from `projects/hellosky-ingestion/threads/vvencill-tinyverse-hierarchy/artifact/expanded-tinyverse/`.
Twelve commits on the page from first export to final; the diff is 363 lines added and 116 removed on a page of
roughly 520 lines, so most of it was rewritten.

## What moved: text out of the way, interaction in

The total visible prose stayed roughly flat (about 585 words in v1, about 580 at the end, counted from the source
strings). The cut was concentrated where it mattered and the rest was restructured:

| Where | v1 | Final |
| --- | --- | --- |
| Title | "Expanded Tinyverse" (a working name) | "HelloSky Hierarchy" |
| Lede | 44 words, two sentences explaining what the numbers and the tree do | 7 words: "Explore hierarchical data from HelloSky’s sample export." |
| Findings | 8 paragraph cards, about 255 words, bold sentence titles | 9-item numbered outline, 26 one-fact bullets, Title Case headings, below the explorer |
| Chart cards | 6 cards, bars plus caption and notes carrying the meaning | 7 cards, one-line unit subtitle, the meaning carried by 23 cycling real examples |
| Interactions | about 8 (search, quick picks, refocus, pan/zoom, raw panel, list pills, one-level expand, row links) | about 18 (below) |

The interactions added, each in response to a specific ask:

1. Every bar card cycles one real example per row beside the bars, with the active row highlighted. Depth shows a
   real chain from a top company to depth 1 through 5; current/former and relationship light up one parent's
   children; portfolio types and the acquisitions funnel show one real pair per row; fields filled shows one raw
   entry with the active field highlighted, so `ownership_pct: null` appears on its own row.
2. Hovering or focusing a row picks its example; hovering the card pauses it.
3. One motion at a time. All seven cycling together "caused my brains to malfunction"; first only the card nearest
   the window's middle moved, then she asked for "just a bit more": the others at half speed, staggered.
4. Every example company opens in the tree; Largest Trees rows carry a ↓ and open theirs.
5. A jump from a card or an outline item leaves "↑ Back to <section>" on the canvas floor, scrolled into view on
   arrival, and the return flashes the card it came from.
6. Overflow expanders sit in the middle of a row ("ABC +N XYZ"), and two pills flank the focus on the sibling row,
   so the reader sees there is more without hunting the row's end.
7. Opening a company expands its deepest branch level by level and zooms to fit the open rows; "N below" opens or
   closes any card's branch. Nokia was listed as a depth-5 tree and opened to one child row.

## Iterations that taught something

- v2: labels were cut off (bar labels on ellipsis, two-line clamp on tree-card names). Fix: wrap, never truncate;
  taller tree cards with the id and actions in a footer row instead of over the name.
- v3: "lean less on captions and small text and more on visual demonstration". Each card became bars plus a
  cycling real example. Relationship and portfolio types split into two cards. The acquisitions card's three bars
  were overlapping subsets drawn as peers (in tree, still held, no id), which read as confusing; it became a
  funnel (all, with an id, found under the acquirer, still held) whose example at each step is the priciest deal
  that stops there.
- v3: findings moved from cards to a numbered outline in the style of the Primary Industry Claims agenda items, then
  below the explorer: the outline is what a reader takes away after exploring, not a preface.
- v4 to v6: the back button had to be on screen at arrival, ideally centered on the canvas floor; the jump now
  aligns the canvas bottom with the window bottom.
- v7: the palette came from the org's Nova Design System (taupe neutrals, blue accent): the 180 in blue-600, crawled
  companies in taupe-700, so the sample stands out from a neutral mass.
- v8: the working name "tinyverse" and a two-sentence lede were "too claude-ish"; the opener became one line naming
  the source and nothing else.
- Final review (fresh reviewer): four claims on the page were hard-coded ("no cycles", "2–5 levels", "none appear",
  "all completed"). All happened to be true; all were rewired to computed numbers, and the "no cycles" one needed a
  new recursive check.

## Seed checks drawn from it

See the "Explorer pages" bullets in SKILL.md § Data viz pass.
