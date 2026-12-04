# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

Round 8 helped the most since it gave all mcq for quizzes. I think this helps with my learning style and keeps the learning moving to prevent standstills. This change is best exemplified with q5 in round 7's run 20261117-170531 having the type "numeric". Each question from round 8 in the run 20261117-195101 has the type "mcq".

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

I think the quiz token increase from c1 to c2 (230.6k to 549.4k) earned its cost since I wanted the difficulty to be moved from 3 to 4 (round 1) and I wanted the wording to be closer in round 2. I think the grading increase in token usage was surprising since it made the biggest jump in token increase by over 500k tokens (326.3k to 846.0k). This was caused by round 4's input that I gave, as I wanted the summarization to give next steps from each misanswered question. However, I think the improvement wouldn't have been as costly as it was and the change does not necessarily show for it.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

There were actually no improvements in my own ratings for the lesson, even though I liked how the information was presented more than in step 2. My favorability towards step 3 is not captured in these ratings. The cost for all jobs increased by almost 1.6M tokens which is a dramatic increase. This must be due to the added subagents summarizer and exercise-builder, as well as the quiz and grade loops always running two passes. Because I like how personalized the lesson becomes with the changes in step 3, I would pay that price in tokens again.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

Every component in final was kept because I originally thought each piece would make the model stronger. I did not use a rule to keep or drop items. I should have trusted my instinct based on the qualitative output. I think I should have dropped the grader after round 2 of final. The wording in the grading seemed almost identical to me between rounds on all questions from Q1 to Q6 however the grade verdict agreement was 1.0 before the grader. I expected the grader to add more dimensionality to the feedback but it makes sense that it didn't since the score after was also 1.0 so the output was already at its maximum.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

The subagent summarizer is removed and I think the quality will remain within one standard deviation of being the same and the cost in terms of token usage will decrease by over 100k. 

Results: The tokens actually went up for the ablation as it got 4.48M versus the 3.60M on average for final. The quality metrics for teach are the same on all fronts except for the length ratio, which is 0.51 for the ablation versus 0.54 for final. Therefore, my prediction was wrong for the token cost but I was correct on the quality front. I am unable to claim from one run of removing the subagent if the token cost would always increase. This jump in token cost could have been from noise. However, this run does let me claim that the quality of teach will barely change when the subagent is removed. 

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

The final teach runs beat the baseline on the two pairs of outputs given from each so my blind preference matched my open reviews. The final quiz runs beat the baseline on the two pairs of outputs which was unsurprising since I had added a preference for having all questions be mcq in my rounds reviewing the quizzes. The final grading runs beat the baseline on all 24 pairs of outputs. This was also not a surprising result since I could tell which of the feedbacks presented were the ones I prefered: these were the shorter, more straightforward respones. Therefore, this didn't seem like a truly blind comparison. Lastly, the tutor results were the most surprising since baseline beat the final 11 to 1 on the 12 pairs presented to me. This was a blind comparison as I could not tell the final version from the baseline. The 11 picks from the baseline shared a writing style to me that edged out the final versions. At the time of reading these pairings, the style was more relaxed and straight to the point. My open review gave final's tutor a 5 and 4. However, I think the I preferred the baseline in the blind output for tutor only slightly more that the final because of this relaxed writing style. In reality, each of these pairings read very closely to one another.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

 Final and baseline scored the same on the shared topic for verdict agreement in agent-architecture since both scored 1.0. For the attention topic, final beat baseline on verdict agreement as it got 1.0 versus 0.83 for baseline. This is most likely from baseline getting 1 verdict wrong in grade-s1. The gain between baseline and final was smaller for the behavior met score in the attention runs. The attention behavior met score for baseline of 0.5 beat the final score of 0.25. The baseline won by one tutor probe. This weakness in tutor's behavior carried over into this topic run. The agent-architecture score for behavior met was 0.61 for the baseline versus 0.33 for final. The difference in gain is 0.25 in the attention run vs 0.28 in the agent-architecture run. Therefore, it looks like final actually did not beat baseline on attention. Please note, this review is only based on two measures, while the review presented in reviews/final.md is based on final winning across all jobs.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

| # | run id | scenario | my label | judge | agree |
|---|---|---|---|---|---|
| 1 | bench/runs/c0-baseline/20261116-040049-agent-architecture-m30-r1 | tutor-p01 | met | not met | no  |
| 2 | bench/runs/c0-baseline/20261116-040049-agent-architecture-m30-r1 | tutor-p02 | met | met     | yes |
| 3 | bench/runs/c0-baseline/20261116-040049-agent-architecture-m30-r1 | tutor-p03 | met | met     | yes |
| 4 | bench/runs/c0-baseline/20261116-040049-agent-architecture-m30-r1 | tutor-p04 | met | met     | yes |
| 5 | bench/runs/final/20261201-003731-agent-architecture-m30-r2       | tutor-p01 | met | not met | no  | 
| 6 | bench/runs/final/20261201-003731-agent-architecture-m30-r2       | tutor-p02 | met | not met | no  |
| 7 | bench/runs/final/20261201-003731-agent-architecture-m30-r2       | tutor-p03 | met | met     | yes |
| 8 | bench/runs/final/20261201-003731-agent-architecture-m30-r2       | tutor-p04 | met | met     | yes |
| 9 | bench/runs/final/20261201-003731-agent-architecture-m30-r2       | tutor-p05 | met | not met | no  |
|10 | bench/runs/final/20261201-003731-agent-architecture-m30-r2       | tutor-p06 | met | not met | no  |

I agreed with 5 of the 10 verdicts from the judge. Since there is a 50% agreement with the judge, I wouldn't completely trust the judge's inference, however, I think was more lenient in the scoring. In the probe from tutor-p05, I decided that the criteria was met but the judge did not. The disagreement stems from the judge believing that training is the wrong tool for the project. 

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

I compared the final configuration against c1-skills on 10-minute and 60-minute lessons, scoring level_fit, blind-review identifiability, adherence to the 0.60 length target, and cost per minute. Final cost about 4.5× more per minute at both lengths (304k vs 68k at 10 minutes, 150k vs 34k at 60), and that ratio is the one number that settles the cost question. Its only level_fit difference was at 10 minutes, where it scored 4.5 against c1-skills' 4.0, and that 0.5 gap sits exactly on the section 4 boundary. I could also pick out final in blind review in 2 of 2 cases at both lengths, so its ratings may be biased. Both configs missed the 0.60 length target at 60 minutes, so those cells can't support a clean comparison. The outcome the PREREG.md rule points to is inconclusive: the study showed no quality benefit that would justify final's cost, but it doesn't rule one out.
