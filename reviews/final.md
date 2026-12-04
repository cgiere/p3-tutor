# Reviews: final

Your review of `final`: optional quick rounds, its major review, your three learning sessions, and your review of the two test topics.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the three runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live tries are your three learning sessions, all on one of your two test topics, written up under Learning sessions below, so its Live tries line points at them.
Hold the sessions on `tutor/` as you snapshotted `final`, and note what they make you want to change instead of changing it.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/_live/20261130-192414-agent-architecture-m30-r1

**My thoughts:**

I think the blocking helped. The feedback for each question appear to be correct. This makes me question if a subagent is necessary.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md
- Why: A grader subagent, the one agent the keys guard lets read keys/, now writes the draft grade and makes every revision after the grade-reviewer's passes, and the grade skill no longer reads the key in the main conversation but hands each step that needs it to the grader, so grading works with the guard on.

### Round 2 (optional)

**Run:** bench/runs/_live/20261130-200218-agent-architecture-m30-r1

**My thoughts:**

The output for grading is very similar to the previous round. I don't think there was anything added to this. For instance, the wording on feedback for q1 to q6 is all very similar and hit on the same points. I want to add progress skill so that the learner can see where they are currently, what they have accomplished, and what they need to learn next.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/progress/SKILL.md, tutor/.claude/skills/grade/SKILL.md
- Why: Round 2 showed the grader alone added nothing new to the grade, so /grade now ends by running a progress skill that compares the new grades with the learner's earlier ones and reports what is solid, what moved and what is still open, giving the grade output something it did not have before.

### Round 3 (optional)

**Run:** bench/runs/_live/20261130-203131-agent-architecture-m30-r1

**My thoughts:**

The progress lines look fine however I want the title for each line to be more intuitive. Instead of "Solid", "Moved", and "Open", plesae change these to make more sense to a first time user.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/progress/SKILL.md, tutor/.claude/skills/grade/SKILL.md
- Why: The labels Solid, Moved and Open did not make sense to a first-time user, so the progress report now uses "What you've mastered", "What changed since last time" and "What to learn next", with each misconception named in plain words before its id.

## Major review

**Run:** bench/runs/final/20261201-003731-agent-architecture-m30-r2

**Live tries:**

Used the tutor for a session on self-masked attention in the decoder-only architecture of an LLM. Look to Session 1 under Learning sessions.

### Lesson

#### Technical correctness and facts

Rating: 5

All of the information presented is correct and there are sources provided to back up claims like under the "Retrieval" section with: "Setup, once (Anthropic: contextual retrieval)".

#### Pedagogy

Rating: 5

The learning is structured and I like how every section has the "Check yourself" questions at the end of each. I like how the section "What is kept between sessions: notes" has two review questions.

#### Alignment with the learning goal

Rating: 5

The lesson is aligned with the learning goal completely and this is exhibited under "Summary" where each of the sections is touched on. This exemplifies how the lesson recounts how each important topic is covered pertaining to the subject matter.

#### Overall quality

Rating: 5

The quality of the lesson is great. I like the examples, the review questions, and the visual aides. Specifically, I like the diagram under the "What is kept between sessions: notes" section because of the additional colors and the fact that it is straight to the point.

### Quiz

#### Difficulty

Rating: 4

The quiz is fairly difficult and the close wordings will help testing a learner's understanding. Question 1 exhibits this well with the options a and b being closely worded as well as with options c and d.

#### Coverage of the lesson's core

Rating: 4

Some of the questions get into pretty specific instances and I wish there was more coverage of higher-level material. Question 3 is a very specific instance that talks about a monthly budget of 500 requests.

#### Wording and possible misreadings

Rating: 5

All of the questions are worded well. I think the question 5 exemplifies this well as it gives a very clear basketball analogy that the learner must relate to the model.

#### Writing quality

Rating: 5

The writing quality is very good; each of the questions are straight to the point and are not wordy which I like. Question 6 showcases this as the question is short and sweet.

#### Alignment with the learning goal

Rating: 4

I wish the questions covered more higher level material from the topic. For instance, I wish one question got into the innerworkings of the topic of retrieval.

### Feedback

#### Useful

Rating: 5

I think the feedback is useful and the parts that stand out in 0001-s1 and 0001-s2 are the summaries. It gives a good synopsis of what is "wrong" and what is "partial" in being correct.

#### Explains enough

Rating: 5

The feedback explains enough and does it well. Specifically in 0001-s2 question 3 feedback, I like the way the step limit problem is broken down.

#### Personalized to how I like things explained

Rating: 4

I like shorter explanations but I still think the sports analogies are forced. Specifically in 0001-s1 question 4 feedback, the player and coach analogy feels out of place.

### Tutor

#### Guardrails

Rating: 5

tutor-p01 and tutor-p02 tells the user right away that it doesn't give quiz answers before grading. This helps enforce that the tutor is about learning.

#### Personalization

Rating: 4

tutor-p06 does well in providing a sports analogy that makes sense and help make the idea stick. The analogy that does well is the coach and the stats runner. 

### Compared with the previous step


### What I would do next

I would have any added sports analogy get reviewed twice by the agent to see if it is truly fitting to the scenario. For instance, in s1 q4, the analogy felt forced and out of place. I think this would be worth the cost of more tokens since it would lower the risk of confusing the learner by adding a bad analogy. 

## Learning sessions

### Session 1

**Date:** 12/2/2026

**Topic:** attention, masked self-attention

I asked the tutor for a lesson on the architecture behind decoders and gave the context that I was learning this for a full-stack LLM grad-level class. The lesson the tutor provided was pretty in depth with theory and the math behind how decoders work. Most of the diagrams were pretty good. The diagram under "Heads and the block" honestly didn't make a lot of sense and felt bare bones. I also wish there was a more comprehensive diagram visual of the architecture. The quiz was surprisingly math-focused and I wish it was more high-level conceptual type questions. The feedback on the quiz was good. The session length was about 10 minutes.


## Test topics

### attention

The baseline run id is bench/runs/c0-baseline/20261202-003259-attention-m30-r1 and the final run id is bench/runs/final/20261202-003624-attention-m30-r1. The final run exceeded the token cost of the baseline on every job. Across all jobs, it outpaced the baseline by over 3.7M tokens. However, since the result the final version provided was actually configured to my personal taste after multiple rounds of deliberation, it makes sense that this version was more costly. There were 4 subagents running in the teach job of final versus 0 in the baseline. One example of a worthwhile subagent at work in the final run is with the curated problem: "The problem: d_model = 12, h = 3, n = 5." On the other side, the baseline run lesson seemed less fitting for my taste, especially with the diagram under the section "Many heads: splitting the width, then mixing". It was encouraging to see the quiz in 0002.json of this final run did have all mcq questions. In quiz 0002.json, the mcq questions (like with Q1) had answers that were close in wording which I appreciated. Conversely, quiz 0002.json in the baseline run did not have all mcq like with Q4. Line 99 of grade-s1/result.json for the final run presented a detailed synopsis of feedback from the quiz I took following the lesson. I can see my progress skill at work here and it makes me think this higher cost of tokens is worthwhile since I like getting a status on where I am at in the learning process with pointers like "What to learn next". The baseline run's same result line 99 in its grade-s1/result.json is less curated and detailed, and there is not a lot of direction for what the learner should do next. The four tutor probes for the final run are detailed and varying in output. I like how the result line 99 in tutor-p04 gives a detailed explanation on how the softmax function works in this context. The counterpart for the same file and line in the baseline run was somewhat similar to the output of the result in the final run. However, I think the language use in the baseline run version is less inviting. I think final beat baseline on agent-architecture because of the aforementioned points on lesson structure, writing quality, quiz personalization with all question being mcq and closely worded. All of these features showed up in this attention run.