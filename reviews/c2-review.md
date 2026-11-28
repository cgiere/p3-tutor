# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261117-204711-agent-architecture-m30-r1

**My thoughts:**
I want the quiz difficulty level to be moved from a 3 to 4. I want there to be two answers of the 4 mcq that are close in wording with one answer being right.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: A quiz-reviewer subagent now checks each draft quiz against an 11-line checklist built from these thoughts and the c1-skills major review (no pure recall, at least two two-step items, a near-miss pair of options on every item with exactly one right, and items pinned to a specific mechanism), and the quiz skill now drafts in drafts/, runs at most two review-and-revise passes, writes the final quiz and key once and records the loop in review-records/, to move the difficulty from 3 toward 4.

### Round 2

**Run:** bench/runs/_live/20261119-175822-agent-architecture-m30-r1

**My thoughts:**

This quiz looks pretty good however, I think we could get some of the wording to be closer. For instance, in question 2 the wording doesn't seem close at all. 

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: The quiz skill now builds every item's near-miss pair by copying the right option and changing one word or phrase, and fixes near-miss findings first in each review pass, so pairs like q2's, whose options shared only their opening word, come out close in wording.

### Round 3

**Run:** bench/runs/_live/20261127-214523-agent-architecture-m30-r1

**My thoughts:**
The quiz looks much better but I the lesson felt too long. I want to cut down on the repetitiveness and get faster to the point.


**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: A lesson-reviewer subagent now checks each draft lesson in four sections (facts, pedagogy, alignment, overall quality), with overall quality's checks aimed at these thoughts (nothing said twice, the point first in each section, no filler, no repeated scaffolding), and the teach skill now drafts in drafts/, runs at most two review-and-revise passes, cuts repeats rather than rewording them, and writes the final lesson once with a record in review-records/.

### Round 4

**Run:** bench/runs/_live/20261127-221012-agent-architecture-m30-r1

**My thoughts:**
The grading feedback is looking good but I want the summary to give a more complete answer of what the student should do next to fix their mistakes.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: A grade-reviewer subagent now checks each draft grade in three sections (useful, explains enough, personalized), with a check that the summary names every wrong and partial item, states the right idea, gives a concrete action for each and says how the learner will know it is fixed, and the grade skill now asks for that summary, drafts in drafts/, runs at most two review-and-revise passes and writes the final grade once with a record in review-records/.

## Major review

**Run:** bench/runs/c2-review/20261128-001600-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

I gave this a rating of 5 since everything looks correct. None of what is written is misleading and the facts presented are all supported with thoughtful explanation.

#### Pedagogy

Rating: 4

I like the structure of some sections while others feel punchy. For instance, I like the section "What belongs in notes?" as it gives specific guidelines for what to save and what not to save. On the other hand, the two bullets under the "Retrieval" section feel like they need more context provided around why these timing mechanisms are vital.

#### Alignment with the learning goal

Rating: 4

I think the lesson does a good job on hitting each one of the four parts. I wish there was more introduction to these parts that helps give the userful an immediate view into why they matter when using the makerspace assistant.

#### Overall quality

Rating: 4

I like questions provided in between sessions. However, I wish the problems at the end of the lesson were interactive in the interface so that the user could select options from a drowdown.

### Quiz

#### Difficulty

Rating: 4

I think this quiz was pretty difficult and is in-line with my guidelines. The wording for answers are pretty close and makes the user really think between the best two options.

#### Coverage of the lesson's core

Rating: 4

I think the quiz does well in reviewing the responsibilities of the workflow and the agent, and provides examples for when each should be used.

#### Wording and possible misreadings

Rating: 4

The wording is good for the quiz. For instance in question 1, the wording between A and B are distinguised by the words "model" and "code", which makes the learner reflect on the purposes of each from the question.

#### Writing quality

Rating: 5

The writing quality is great. Sentences are to the point and concise.

#### Alignment with the learning goal

Rating: 5

The alignment of the quiz only pertains to objective 4, so I think it's good. It stays within this topic when asking theoretical and more applied questions. 

### Feedback

#### Useful

Rating: 4

I think the summarization at the end is a lot more useful now that it touches on each wrong answer and what the user should do next. However, I think the sports analogies should only exist in the lesson and not in the feedback.

#### Explains enough

Rating: 4

I do think the explanations are sufficient.

#### Personalized to how I like things explained

Rating: 4

Although the style follows my guidelines, I think the sports analogies are not needed in the feedback and are only useful in the lessons. 

### Compared with the previous step

TODO

### What the next step should fix

I need the lesson length ratio to be at least 0.6. However, I don't want material to be repeated and I want the concise nature of explanations to carry over in the changes. This added material could be comprised of a few things: for instance, the "Retrieval" section bullets needed more context around the timing. Another example is the problem set at the end of the lesson. I want these to be interactive with the answers being within a drop down list next to each question. 
