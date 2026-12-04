# Pre-registration: the length study

This file is for 598E students, for whom the length study is the required rider, and for 498E students who chose it as their stretch.
Everyone else can ignore it or delete it.

A pre-registration is a claim you write down, with the analysis that will judge it, before you can see the answer.
Its value is that the claim can be wrong in a way anyone can check, and that you cannot bend it afterwards to fit the numbers.
A clear "no difference as large as the one I cared about" scores as well as a confirmation, so you have no reason to hedge.

**Git history is how I will know the order.**
Fill in sections 1 to 4 and commit this file before the first of the eighteen length-study runs.
`uv run p3 check --final` reads `git log` and confirms that the commit came first.
After that commit, do not edit sections 1 to 4.
If something must change, add a dated entry in section 6 and leave the original as it was.
Section 5 you write at the end, after the runs and the comparisons.

Each section that needs your words ends with a marker line.
Replace that line with your answer; `uv run p3 check --final` fails while one is left.

The design is fixed: two configs, three lengths, three teach-only runs in each cell, on the shared topic.

| | 10 minutes | 30 minutes | 60 minutes |
|---|---|---|---|
| `c1-skills` | 3 runs | 3 runs | 3 runs |
| `final` | 3 runs | 3 runs | 3 runs |

```
uv run p3 bench --config c1-skills --only teach --minutes 10 --repeats 3
uv run p3 bench --config c1-skills --only teach --minutes 30 --repeats 3
uv run p3 bench --config c1-skills --only teach --minutes 60 --repeats 3
uv run p3 bench --config final --only teach --minutes 10 --repeats 3
uv run p3 bench --config final --only teach --minutes 30 --repeats 3
uv run p3 bench --config final --only teach --minutes 60 --repeats 3
```

After the runs, one blind comparison per length, each pairing only the study's teach-only runs at that length, three pairs each:

```
uv run p3 compare c1-skills final --job teach --teach-only --minutes 10
uv run p3 compare c1-skills final --job teach --teach-only --minutes 30
uv run p3 compare c1-skills final --job teach --teach-only --minutes 60
```

`--teach-only` matters at 30 minutes, where the ladder's full runs of `c1-skills` and `final` hold a 30-minute lesson too; it keeps them out, so every length is paired the same way.
These three sessions are your second blind comparison of the project, beside `c0-baseline` against `final`, and you make no other on top.
The numbers for every cell come from one command:

```
uv run p3 report --configs c1-skills,final --teach-only
```

---

## 1. Hypothesis

One or two sentences: as the requested length grows from 10 to 60 minutes, which config loses more quality, in which measure, and why you expect it.
For example: "The single-agent `c1-skills` loses more than `final` as lessons get longer, because one context writing a 60-minute lesson drifts from the plan, so its `teach_facts_correct` falls further from 10 to 60 minutes, and `final` wins more of the blind pairs at 60 minutes than at 10."
It should be something you could be wrong about.

Both c1-skills and final will score 5 at 10 minutes for level_fit, however, final will score a 5 at 60 minutes whereas c1-skills will score less than that at 60 minutes. This will be from less rounds of working out kinks between final and c1-skills that helped hone in on the personalization for the learner.

---

## 2. The smallest difference that matters

Choose one primary measure now, so you cannot pick the better one afterwards, and say how large a difference in it would matter to a learner, and why that size.
Call it Δ (delta).

Know what three runs per cell can show before you choose.
There are three blind teach pairs at each length, and even 3 of 3 for one config has a two-sided sign-test p-value of 0.25, so no single length can settle a preference on its own.
Across all three lengths there are nine pairs: 8 of 9 gives a p-value of about 0.04, and 7 of 9 about 0.18.
An objective measure, such as `teach_facts_correct` or the judge's level fit, gives three numbers per cell, and you can see a difference only when it is larger than the spread between the three runs.
So choose a Δ that is large enough to matter and large enough for three runs to see.

My primary measure is level_fit and the smallest difference that would matter would be 0.5. For instance, the difference in rating from 3 to 4 between c1-skills and final's (respectively) level_fit at 60 minutes each could affect a learner's ability to understand concepts and retain information. This would mean that the cell's mean has moved by 0.5. If the level_fit isn't good enough for a learner, they won't be able to sequentially learn material in a way that is impactful.

---

## 3. The measures

Name each measure you will report, and how you will compute it.
At least these:

- **Your primary measure** from section 2, per cell, as the mean and the range of the three runs.
- **The blind comparison** of `c1-skills` against `final` at each length, one session per length, never across lengths, and `final`'s share of the non-tie picks at each.
- **Length accuracy:** `teach_length_ratio` per cell, the lesson's estimated reading time against the minutes requested.
  It is a rough estimate at 150 words a minute, and a "60-minute" lesson that is really 35 confounds every other measure, so say now what you will do with a cell whose lessons miss their length.
- **Cost against length:** tokens per minute of lesson for each config, and whether `final`'s overhead grows in step with length or faster.
  Say whether you divide by the minutes requested or by the estimated minutes.

My primary measure will be the level_fit measure and this will be included in each cell, as the mean and the range of the two runs. I will also include the blind comparison which finds the final's share of the picks that aren't ties at each length. Additionally, included will be the length accuracy; more specifically, teach_length_ratio for each cell. If a cell whose lesson misses their length, I will flag the cells that missed the threshold. Lastly, I will include the cost against length so that I measure tokens per minute of lesson. I will divide by the estimated minutes in the lesson.

---

## 4. The analysis, and what each result will mean

The comparison is the change from 10 to 60 minutes in your primary measure, for each config, read against the spread of the three runs.
Write the rule now.
This is the default rule, and you can tighten it, but do not loosen it after you see your numbers.

| The result | I will say |
|---|---|
| the two configs' changes differ by Δ or more in the direction I predicted, and the three runs' ranges at 60 minutes do not overlap | supported |
| they differ by Δ or more in the other direction, and the ranges at 60 minutes do not overlap | contradicted: the opposite holds on these runs |
| they differ by less than Δ | no difference as large as Δ on these runs, with the ranges reported |
| anything else | inconclusive with three runs per cell, and I say so |

Then name the threats to validity you will report (lecture 22): blinding failures (your could-tell share at each length), judge bias toward longer outputs (lecture 24), the rough length estimate, and three runs per cell.
Say which one worries you most for your hypothesis.

I am going to keep the table as written because this is supported. There are four threats to validity and I think the most problematic would be bias towards longer estimates as being better. If there is a cell that is above the length ratio of 0.6, then the judge will have bias towards these cells as being of higher quality with better coverage of the material. Blinding failures is also a threat to validity since I could recognize a lesson having been produced by an agent that I know the writing of, which wouldn't produce a true "blind" test. Additionally, the rough length estimate is a validity threat since the actual reading time could be less or more than the suggested time. Lastly, two runs per cell is a threat to validity since two runs or scores per cell limit what any one cell can show. These two scores could be different from pure randomness and could add noise to what the run actually produced. 

---

## 5. Outcome (write this after the fact)

What did each measure show, cell by cell?
Which row of the table in section 4 is it?
Did the lessons meet their lengths, and what did the cost per minute of lesson do?
What would you do next, and what would you want a reader to take from this?

| config | minutes | level_fit mean (range) | length ratio (on length?) | tokens per estimated minute | final's blind share | 
|---|---:|---|---|---|---|
| c1-skills | 10 | 4            | 0.76 yes | 68k  |  —  |
| c1-skills | 60 | 4            | 0.52 no  | 34k  |  —  |
| final     | 10 | 4.5 (4 to 5) | 0.76 yes | 304k | 2/2 |
| final     | 60 | 4            | 0.45 no  | 150k | 2/2 |

The one level_fit difference is seen in the final 10 minute runs where one of the two runs scored a 5. Both of the 60-minute cells miss their length targets of 0.60. To help mitigate cells that miss, in the future I could create another subagent "length-analyzer" that is checking the output after every run and is working with the other agents to ensure the 0.60 threshold is always met. The final's blind share is met 2/2 for both 10 and 60 minutes, which is a blinding threat since I could tell 2 of the 2 for both 10 and 60 minutes. Row 4 meets the criteria outlined in section 4 since there is a difference of -0.5 for final in the level_fit from 4.5 to 4.0, whereas level_fit stays at 4.0 for c1-skills. This sits right at the boundary outlined in section 4. Row 1 fails on direction, row 2 fails on the overlapping ranges, and row 3 fails because 0.5 isn't less than the delta. However, row 4 is inconclusive. As previously stated, the 60-minute cells for c1-skills and final both did not meet their thresholds. Per-minute cost is computed from the length ratio, so it can't be used to explain that ratio. The drop at 60 more likely reflects fixed costs spread over more minutes. At 10 minutes: 304k / 68k ≈ 4.5×. At 60 minutes: 150k / 34k ≈ 4.4×. The ratio stayed about the same. Final costs roughly four and a half times as much per minute as c1-skills at both lengths. Both per-minute costs fell by about half between 10 and 60 minutes (304k to 150k, and 68k to 34k), so the gap between them closed at the same rate. So final's overhead doesn't grow faster than length. Going back to the previously mentioned subagent that I would add "length-analyzer", I could have this subagent run more than two passes for each cell to help make the study more conclusive. The reader should conclude that: Final cost about 4.5× more than c1-skills at both lengths, and the study did not show a quality benefit that would justify it. The single level_fit difference sits at the decision boundary and is inconclusive. Final was also identifiable in blind review, so its ratings may be biased, and both configs missed the length target at 60 minutes. The evidence neither supports adopting final nor rules out a real benefit.

---

## 6. Amendments

Dated entries only, one per change, each saying what changed and why.
Leave this section as it is if nothing changed.
