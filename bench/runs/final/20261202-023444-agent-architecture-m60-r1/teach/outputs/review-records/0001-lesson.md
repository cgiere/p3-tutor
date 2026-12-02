# Review record: lessons/0001-context-and-memory-in-an-agent.html (O3, 60 minutes)

Passes run: 2 (exercise-builder ran first and produced 16 dropdown exercises).

## Pass 1: 68 findings
- Facts: essay's three techniques misnamed; page/section token size inconsistent; 80-page check contradicted design check; profile-vs-tool design inconsistent; caching figure over-generalized. All fixed.
- Terms: chunk, BM25, system of record, session undefined or used early; notes/profile/database blurred. Defined at first use; two named stores.
- Repetition (largest group): cut the 1M-window box, the Section 2 example, the Mia example, the monthly-cost example, the up-front/just-in-time table, the retrieval statistics, the beta-compaction bullet, the privacy bullet, the stale-notes table row, and all "Show the answer" repeats under dropdown checks.
- Not changed: Section order (budget before compaction), because the cost levers use only the history-resend idea from Section 2; "Idea:" labels; section tags in feedback.
- Added: a retrieval-failure dropdown check.

## Pass 2: 52 findings
- Fixed: 40-page manual item (now a 30-manual library); caching "only sensible" overclaim; essay's "multi-agent architectures" wording; docs-vs-loop attribution; "tool writes replies" error; contextual-retrieval result condition; Figure 1 "room left" label; "Step" column renamed "Part"; missing-record rule taught before Sam's practice; prompt caching defined; reranking removed; filler sentences cut.
- Not changed, with reason: merging budget into Section 2 and cutting sub-agent/compaction rows (the mission asks for cost control and the essay's techniques); pre-filling step 2 of the first "Your turn" (kept as retrieval of the resend idea); removing solution tables (LESSONS.md requires solutions on demand); the cut of BM25 and the example test (they serve the mission's "find the right page" goal); Summary was replaced by the summarizer's fragment as returned.
