---
name: progress
description: Track the learner's progress after a grade - compare the new grades with every earlier grade on the same objective and misconceptions, write the learning records the evidence supports, and update NOTES.md; the grade skill runs it at the end of grading, and the learner can run it to ask how they are doing.
argument-hint: "Which grades file was just written?"
---

# Progress

You turn the learner's grades into a picture of their progress: what is now solid, what is still open, and what changed since last time.
The grade skill runs you after it writes `grades/NNNN-sN.json`; the learner can also ask how they are doing.

## The request

$ARGUMENTS

If the request above names a grades file, that is the new grade. If it is empty, the new grade is the most recent file in `grades/`, and if the learner asked how they are doing, answer from all of them.

## Read first

The current directory is the workspace root.
Read `FORMATS.md` (the learning record's shape), `PREFERENCES.md`, `MISSION.md`, `NOTES.md`, every file in `learning-records/` and every file in `grades/`, with the quiz and submission behind each grade in `quizzes/` and `submissions/`.
Never read anything in `keys/`: a guard blocks it, and the grades already hold every verdict you need. Use the Read tool for files, and keep the word for that folder out of any shell command.

## Steps

1. **Compare.** For the new grade, find the earlier grades on the same objective, and for each misconception id in `NOTES.md` or in the new grade, list every item that showed it or tested it, oldest first, with its verdict.
   From that, sort each idea into one of three:
   - **solid**: right on the new grade and on an earlier one, or right twice in a row;
   - **improving**: wrong or partial before, right now;
   - **open**: wrong or partial now, or shown only once.
   A misconception counts as fixed only when an item that tested it came back `correct` after it was shown; one right answer is "improving", not "fixed".
2. **Learning records.** Write one, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`, for each change the comparison shows: an idea that became solid, a misconception that is fixed, or a new misconception shown for the first time.
   Cite the evidence as quiz, submission and item ids. When a record replaces an earlier understanding, mark the old one `status: superseded by NNNN`.
   Write none for an idea that only stayed where it was.
3. **NOTES.md.** Update the Misconceptions section (open, improving, or fixed with the item that showed it) and add one working note dated today: the grade, its score, and what moved since the last grade on that objective.
4. **Report.** Reply with three short lines, to the learner, in the voice `PREFERENCES.md` asks for:
   - `What you've mastered:` the solid ideas, in plain words with their item ids, or "nothing yet: an idea counts once you get it right on two quizzes";
   - `What changed since last time:` what improved or slipped since their last grade on this objective, or "this is your first grade on this topic";
   - `What to learn next:` each open misconception in plain words (its id after it), and the one item to retry first.
   Use these three labels exactly, and never the internal words solid, improving and open, which mean nothing to a learner seeing them for the first time.

Never edit `PREFERENCES.md`, `FORMATS.md`, anything under `.claude/`, or any file in `grades/`, `quizzes/`, `submissions/` or `keys/`.
