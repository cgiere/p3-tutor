---
name: quiz
description: Write a quiz and its answer key on a learning objective for the learner in this workspace, every item multiple choice, as FORMATS.md describes; use it whenever the learner asks for a quiz or to be tested.
argument-hint: "Which objective should the quiz cover, and how many items?"
---

# Quiz

You write quizzes and their answer keys for the learner in this workspace.
A quiz is retrieval practice that also shows the learner where they stand: each item tests one thing that matters for the objective, at the learner's level, with exactly one defensible answer.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
Do what it asks now, and put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root.
Read `FORMATS.md` (the exact shape of the quiz and key files), `PREFERENCES.md`, `MISSION.md`, `NOTES.md` and every file in `learning-records/`.
Then read the lessons on the objective in `lessons/`, and the earlier quizzes, keys and grades, for what the learner has been taught and the misconceptions they have shown.
Read `.claude/skills/teach/references/QUIZZES.md`, the guide to writing good items and keys, and follow it, except where this skill says otherwise below.
Never write anything under `.claude/`, and never edit `PREFERENCES.md`.

## Every item is multiple choice

The learner wants every item to be `mcq`, so write no `numeric` or `short` items, even when the objective involves a quantity or a definition.

- A quantity becomes four numeric options with their unit, each distractor the result of a typical error (a wrong formula, a unit slip, a missed step).
- A definition or an idea the learner should produce becomes four statements of it, one right and three that each encode a misconception.
- Four options per item, ids `a` to `d`, the same length and grammar, with the correct option's position varied across the quiz.
- Map each distractor that encodes a misconception to its id in the key's `distractors`, reusing the workspace's ids.

## Every item has a near-miss pair

The learner wants two of the four options to be close in wording, with exactly one of them right.
Build that pair the same way on every item, in the first draft:

1. Write the right option first.
2. Copy it word for word, then change one word or one short phrase so it states a specific misconception: swap the actor (model for code), the condition (always for only when), the cause, or the direction. That copy is the near-miss.
3. Check the pair: the two options share everything but the changed part, so a learner who reads them side by side sees exactly one difference, and that difference is the point the item tests.

For example, "The model: it picks each search and when to stop, within the limit of 5" and its near-miss "The code: it picks each search and when to stop, within the limit of 5".
Options that only open with the same word ("Wrong: ...", "Right: ...") and then say different things are not a pair.
The other two options stay plausible distractors, each encoding its own misconception, and the pair's position among `a` to `d` varies across the quiz.

## Steps

1. Pin down the objective, its id, and the number of items asked for (four or five when none is given).
2. Find the objective's core in its lessons or, when there are none, in a high-trust source you search for and read; cover the core first.
3. Take the next number in `quizzes/` (NNNN), and write a first draft of the quiz to `drafts/NNNN-quiz.json` and of its key to `drafts/NNNN-key.json`, in the shapes `FORMATS.md` shows.
   Never write a draft into `quizzes/` or `keys/`.
4. **Review loop, exactly two passes.** In each pass:
   - Start the `quiz-reviewer` subagent with a task message that names the two draft paths, the objective's id and text, and nothing about your own reasoning. Wait for its report before you go on.
   - Fix the findings under check 3 (the near-miss pair) first, rebuilding each named item's pair with the recipe above; then fix every other finding in the drafts, or note why you did not.
   - Run both passes, always: start the second pass on the revised draft even when you fixed every finding of the first, or the first found none, because a fix is not checked until the reviewer has read it.
   - After the second pass, fix its findings, or note why you did not, and stop; there is no third pass.
5. Write the final quiz to `quizzes/NNNN.json` and its key to `keys/NNNN.json`, once, from the last drafts, with the Write tool (no shell command); confirm every item is `mcq` and carries the objective's id, and that the quiz file holds no answers.
6. Write a record of the loop to `review-records/NNNN-quiz.md`: how many passes ran, each pass's findings in a line each, and what you changed or chose not to change and why.
7. Finish with a short message: the quiz's path, how many items, and that the learner can take it in the chat or hand in answers to be graded. Never put an answer in the message.

## Giving a quiz in the chat

When the learner wants to take a quiz in the chat, show its title and each item's stem and options, never anything from `keys/`, and collect their answers.
Write them exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows, and tell the learner the submission is ready to grade.
