# The SUP-713 ticket reply calibration pair

A Linear reply to Zain (PM) answering his three questions on a proposed job-function fix, 2026-10-22. Claude's draft, her edit, and the rulings extracted from the diff. Her text is verbatim, typos intact; never correct them. An agentless, interview-form rewrite of the draft also existed; she edited this earlier draft instead.

Register: an internal ticket thread, two named colleagues, the customer in the thread. The abstract end of the dial for the mechanism, first person for the stance.

## The draft

> @Zain Jeddy answers below. Counts are from production on 2026-10-22: current employments (a start date and no end date) and the distinct people holding them, with Leaderverse people alongside.
>
> **1. What the title normalizes to**
>
> `executive vp siemens combustion business`. Your read is right: "vice president" is rewritten to `vp` before matching, which removes the `president` that would have matched General management. Nothing else in the title is a keyword.
>
> **2. How many**
>
> 1.15M current employments carry a VP, SVP or EVP title and no function. They belong to 1.12M people, 823K of them in Leaderverse. Real gap, not a handful.
>
> | Title type | Current employments | People | Leaderverse people | Examples |
> |---|---|---|---|---|
> | Bare level, nothing else in the title | 621K | 608K | 390K | Vice President, Senior Vice President, VP, EVP |
> | Level plus a unit or area | 528K | 514K | 437K | Executive Vice President Siemens Combustion Business, Vice President of Development |
>
> All but two of the bare VP titles are blank. A VP title with more words gets a function about three times in four (1.47M of 2.0M). The second row also holds titles blank on purpose, because their other word is one we removed as too broad (VP of Growth, VP Strategic Partnerships); in the full title history that's roughly a quarter of the row.
>
> **3. Conflicts**
>
> Three. The first changes how the fix has to be built.
>
> 1. A key that works like bare President would not let the functional word win. `president` is a role word, and role words outrank area words, so "President Marketing" already reads General management. A `vp` key with the same weight would do the same to "VP Marketing". Pinning it to the last-resort tier doesn't save it either: it would tie with the other last-resort words (product, law, account, technology), and General management wins every tie, so "VP Product" would flip from Product management. The fix has to be a fallback in the resolver instead of a keyword: when nothing else in the title assigns a function and the title has a VP token, return General management.
> 2. A plain `vp` match also catches AVPs, since "Assistant Vice President" normalizes to `assistant vp`. That's 178K current AVP employments with no function, plus 36K Associate Vice Presidents. More than half the AVPs (56%) work at a bank, so the fallback should exclude both explicitly. Same question for the titles blank on purpose: by default the fallback would label VP of Growth as General management, undoing that removal.
> 3. Banks. At a bank, Vice President is a mid-level rank, not someone running a business, and labeling can't see the employer, so every bank VP with no function word would show up in General management searches. About one in five of the 608K people with a bare VP title works at a bank: 118K, nearly all of them in Leaderverse. That's a rough cut by employer industry tag (anything containing "bank"). @gannon.kast should weigh in on whether that's acceptable. Separately, part of the second row names a function we just don't have a keyword for yet: Development, Construction, Events, Philanthropy. Those deserve their own keywords before a fallback absorbs them as General management.
>
> Suggested fix: a resolver fallback for VP, SVP and EVP only, AVP and Associate VP excluded, with keywords for the top unit words added first. Whether bare "Vice President" goes to General management or stays blank is Gannon's call.

## Her edit

> @Zain Jeddy Counts are from production from toady (10/22/2026), current employments (a start date and no end date) and the distinct people holding them, with Leaderverse counts alongside.
>
> **1. Title Ticket Root Cause**
>
> For `executive vp siemens combustion business`, you're right: "vice president" is rewritten to `vp` before matching, which removes the `president` that would have matched General management. Nothing else in that title is a keyword.
>
> **2. Current Counts**
>
> 1.15M current employments carry a VP, SVP or EVP title with no function. They belong to 1.12M distinct people, 823K of them in the Leaderverse.
>
> | Title type | Current employments | People | Leaderverse people | Examples |
> |---|---|---|---|---|
> | Bare level, nothing else in the title | 621K | 608K | 390K | Vice President, Senior Vice President, VP, EVP |
> | Level, plus a unit or area | 528K | 514K | 437K | Executive Vice President Siemens Combustion Business, Vice President of Development |
>
> All but two of the bare VP titles are unmatched. 75% of VP titles with modifiers words gets a function (1.47M of 2.0M). The second row also includes titles left empty on purpose, because their other word is one we considered as too broad to match a function, for example "VP of Growth" or "VP, Strategic Partnerships".
>
> **3. Considerations**
>
> I agree the proposed fix to add fallbacks for the VP tokens. We can defintiely make these changes, but the following need to be decided on before I can solidify the logic.
>
> 1. A job function key that works the same as bare President prevents the functional words from matching functions. GDU treats `president` as a role word, and role words outrank area words, so "President Marketing" is labeled General Management, not Marketing. A `vp` key with the same weight would do the same to "VP Marketing", which contradicts previous feedback from Jaquline and her team. Moving it to the last-resort tier introduces antoher issue: it would tie with the other last-resort words (product, law, account, technology), and General management wins every tie, so "VP Product" would flip from Product management. The fix has to be a fallback in the resolver instead of a keyword: when nothing else in the title assigns a function and the title has a VP token, return General management.
> 2. A plain `vp` match also catches AVPs, since "Assistant Vice President" normalizes to `assistant vp`. We'd need to expand our subsitution logic to exclude these AVP titles. If we create this plain catch, we need to decide on titles excluded on purpose: by default the fallback would label VP of Growth as General management, opposite our previous decision on this.
> 3. Banks. At a bank, Vice President is a mid-level rank, not someone running a business, and labeling can't see the employer, so every bank VP with no function word would show up in General management searches. A loose estimate indicates 19% (118K) of the 608K people with a bare VP title in GDU work in banking. We need to decide whether that's acceptable until we're able to support industry-aware labeling.
> 4. Some VP titles name functions we just don't have a keywords for yet: Development, Construction, Events, Philanthropy. We need to decide if those deserve their own keywords before a fallback absorbs them as General management.

## The rulings, from the diff

1. **Agree first, then list the decisions.** "Conflicts" became "Considerations", and the section now opens on agreement and commitment: "I agree the proposed fix… We can defintiely make these changes, but the following need to be decided on before I can solidify the logic." Every numbered item ends on a decision ("We need to decide whether…", "we need to decide if…"). A reply to someone's proposed fix confirms the plan, owns the build, and lists what is still open. It doesn't audit the proposal.
2. **People in the thread keep their pronouns.** "Your read is right" → "you're right"; "I agree", "we", "our previous decision". The agentless rule (banned-tells.md, dangling conversational pronouns; the external-review-reply house format) governs documents that circulate. A two-party ticket thread keeps the people who are in it.
3. **The team decides; the customer is not handed the call.** "@gannon.kast should weigh in on whether that's acceptable" → "We need to decide whether that's acceptable until we're able to support industry-aware labeling." The customer's @-mention is gone, and the decision carries an interim frame that names the roadmap item that would retire the compromise.
4. **Numbers appear only where they feed a decision.** The AVP counts (178K, 36K, 56% at a bank) are cut and replaced by the action they imply: "We'd need to expand our subsitution logic to exclude these AVP titles." The bank share stays because it is the input to decision 3. Its caveat moves up front as "A loose estimate indicates", and the method parenthetical and "nearly all of them in Leaderverse" are cut. "Roughly a quarter of the row" is cut because it was a different grain (full title history) from every other number in the reply.
5. **Literal verbs over metaphor.** "Would not let the functional word win" → "prevents the functional words from matching functions"; "doesn't save it either" → "introduces antoher issue"; "already reads General management" → "is labeled General Management, not Marketing". The last one reconfirms the generic-coinage-verb rule in banned-tells.md: "reads" never means "is labeled".
6. **Name the system and the stakeholder.** "`president` is a role word" → "GDU treats `president` as a role word", which marks it as a design choice rather than a fact of language. The consequence is tied to "previous feedback from Jaquline and her team": a technical consequence lands when it names the prior ruling it would break.
7. **Precise status words.** "Blank" → "unmatched" (no keyword fired) and "left empty on purpose"; "people" → "distinct people"; "removed as too broad" → "considered as too broad to match a function", which says why instead of naming a process step.
8. **Headers name the content in the reader's frame.** "What the title normalizes to" → "Title Ticket Root Cause"; "How many" → "Current Counts"; "Conflicts" → "Considerations".
9. **Inline examples, not parentheticals.** "(VP of Growth, VP Strategic Partnerships)" → "for example "VP of Growth" or "VP, Strategic Partnerships"".
10. **A "Separately" inside an item is a new item.** The keyword-gap tail of the banks item became item 4, with its own decision.
11. **Cuts.** The "answers below" opener; "Real gap, not a handful." (a reframe built on the asker's own phrase); and the closing "Suggested fix" paragraph. The reply ends on the last decision, with no recommendation restated.
