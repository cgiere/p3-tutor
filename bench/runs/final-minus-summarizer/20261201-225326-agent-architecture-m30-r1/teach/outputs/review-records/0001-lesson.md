# Review record: lesson 0001, context and memory (O3, 30 minutes)

Passes run: 2 (after the exercise-builder turned 12 practice items into dropdowns).

## Pass 1 (49 findings)
- Facts: the worked example's 150,000-token manual contradicted the lesson's own "under 200,000 tokens, RAG is optional" rule; "clearing keeps a note" was not in the sources; the cost claim ignored caching; the `list_sections` tool idea was unsourced; "training is per machine" was missing from the givens. Fixed or cut.
- Terms: session and step were undefined; retrieval was used for three things. Defined session and step; retrieval now means document passages and notes are a separate term.
- Repetition: "model only sees what is re-sent", "new session starts empty", "every call pays again" and clearing each appeared four to seven times. Cut the mix-ups section, the solution table, the whiteboard analogy, the security aside and most restatements.
- Scope: cut the contextual-retrieval numbers and BM25, just-in-time retrieval detail, and the memory-tool API detail.
- Practice: "why" dropdowns tested slogan matching. Replaced them with plain hint text; replaced the RAG-pipeline check with a manual-size scenario.
- Also found by me: Figure 1 showed three calls where the loop has two. Redrawn with two calls. Replaced an unverified Reddit link with the Claude Community page found in search.
- Added a cost-per-request section with a token table, since the mission is a small budget.

## Pass 2 (38 findings)
- Facts: "above 200,000 tokens retrieval is needed" overstated (windows can be 1M tokens); 450 pages at 250,000 tokens broke the 500 pages = 200,000 ratio; "window" was used for "context"; the cost table ignored output tokens. Fixed: the 200,000 figure is now a rule of thumb with cost as the real reason; manual is 700 pages, 280,000 tokens; context versus window terms corrected; the table says it ignores output tokens.
- Practice: the steps check was answerable from a copied phrase and repeated in Your turn step 4. Changed the check to a refetchable versus non-refetchable result. Added a sorting practice (notes, context, manual) and a cost check. Made Your turn step 2 option b a single answer and removed the method hints.
- Repetition and filler: cut the duplicate cost arithmetic from the window section, "bigger is not free", the just-in-time sentence and the sub-agents mention.
- Not changed: kept the mission box and meta bar (the template needs them); kept "Check yourself" labels; did not add a second worked example, since the sorting practice and cost section already extend the practice. Your turn steps 1 and 5 still resemble the worked example by design, as the faded-steps pattern.
- Length: the estimate was near the low edge of the 2,700 to 6,750 word range, so the added sorting and cost sections were kept to stay inside it.
