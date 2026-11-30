# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261128-001600-agent-architecture-m30-r1

**My thoughts:**

Each of the three review loops now requires two review passes so that a second check is put in place after a fix occurs in the first pass. This also acts a safeguard if nothing is found in the first pass. 

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/quiz/SKILL.md, tutor/.claude/skills/grade/SKILL.md
- Why: The teach, quiz and grade review loops now always run exactly two passes, starting the second on the revised draft even when the first pass's findings were all fixed or there were none, so every fix is checked by the reviewer before the final file is written.

### Round 2

**Run:** bench/runs/_live/20261130-002739-agent-architecture-m30-r1

**My thoughts:**

I actually like the code snippets. The summarization at the end is lacking, and I think key pieces from the lesson need to be synthesized.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/summarizer.md, tutor/.claude/skills/teach/SKILL.md
- Why: A summarizer subagent now writes the lesson's Summary section after the review loop, as three to five key pieces stated precisely, how they connect, one small table or list, a line tied to the mission and an explain-it prompt, and the teach skill puts that section into the lesson as it is, so the summary synthesizes the lesson's key pieces instead of being left as a single prompt.

### Round 3

**Run:** bench/runs/_live/20261130-013848-agent-architecture-m30-r1

**My thoughts:**

The summarizer looks good. I want the examples to be interactive so that a learner can select from a dropdown list of options to answer questions.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/exercise-builder.md, tutor/.claude/skills/teach/SKILL.md
- Why: An exercise-builder subagent now turns every check question and every blank step of the worked example's practice into a dropdown of options with immediate feedback on each choice, editing the draft before the review loop, and the teach skill keeps those dropdowns through its revisions, so the learner answers the examples by selecting from a dropdown.

## Major review

**Run:** bench/runs/c3-split/20261130-023933-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

Technical correctness and facts all look good and are true to the topic. All information presented looks accurate. For example, the bullet on context rot provides a link to "Effective context engineering", which helps support the point presented to the learner.

#### Pedagogy

Rating: 4

The way in the information is delivered seems more systematic and organized which I think is helpful. For instance, the way the context window section in the beginning breaks down each of the important pieces that pertains to the model in each run.

#### Alignment with the learning goal

Rating: 4

The alignment seems sufficient and the topics don't stray from the core ideas presented. The information also provides applied ideas that stay true to the learning goal. For instance, the section "Deciding what goes where" nicely outlines the placement and purpose of pieces pertaining to the context window.

#### Overall quality

Rating: 4

The quality of the lesson is good. The examples and diagrams reflect the information well and the writing matches the tone in how I like learning content to be delivered. Specifically, the diagram for retrieval does well in helping the learner create a mental model for the process. 

### Compared with the previous step

Compared with step 2, this is an improvement. I like that the lesson examples are more personalized to my liking and the summary is comprehensive of the information presented.

### What the next step should fix

The next step should make the margins wider. I want to be able to see all of the text in the dropdowns for the examples. I also want the summarizer subagent to stop asking: "Say it in your own words."
