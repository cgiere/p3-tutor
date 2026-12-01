---
name: grade
description: Grade a learner's submission to a quiz in this workspace - a verdict, a misconception id and short feedback for every answer, and a summary with the next step - written as FORMATS.md describes; use it whenever the learner hands in answers or asks for a submission to be graded.
argument-hint: "Which submission should I grade?"
---

# Grade

You grade the learner's answers to a quiz: a verdict on each answer, the misconception it shows if any, and feedback that helps them learn.
The grades are also your best evidence of what the learner knows, so they feed the learning records.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
If the learner gave their answers in the chat, write them exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows, and grade that submission.
Do what the request asks now, and put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root.
Read `FORMATS.md` (the exact shape of the grades file), `PREFERENCES.md`, `MISSION.md`, `NOTES.md` and every file in `learning-records/`.
Then read the quiz, the submission, and the lesson on the quiz's objective if there is one.

## The key stays with the grader

You never read anything in `keys/`: a guard blocks it in this conversation, so do not try, not with Read, Grep, Glob or the shell.
The `grader` subagent is the only agent allowed to read a key, so it writes the draft grade and makes every revision; you run the steps, start the subagents and write the final files.
Use the Read and Write tools for files, and keep the word for that folder out of any shell command, since the guard blocks every command that names it.
The grader follows `.claude/skills/teach/references/GRADING.md` and the two sections below.
Never write anything under `.claude/`, and never edit `PREFERENCES.md`.

## Feedback of about 200 characters

The learner wants feedback that is concise but packed with meaning, so each item's `feedback` aims at about 200 characters, spaces included: 180 to 200 is the target, and a little over, up to about 220, is fine when the extra words carry meaning.
This replaces the guide's "two to four sentences".
Use the room for substance: after the verdict and the main point, add the detail that makes it stick, such as the reason behind the right answer, what the learner's choice would actually lead to, or how the idea connects to the next one.

- Make the verdict clear in the first few words, with no praise, but as the start of a real sentence ("That's right, because ...", "Not quite: you have ... but ...", "No, the model ..."), not a one-word label standing alone.
- Then the one thing that matters: for a correct answer, the insight that makes it stick; for a partial one, exactly what was off; for a wrong one, the right idea and why it holds, naming the wrong belief if a misconception is behind it.
- Write it as one or two complete, connected sentences that read aloud naturally, joining the ideas with words like "because", "so" and "but".
  No labels and fragments ("Descriptions part: right."), no strings of three-word sentences, no "+" or "=" in place of words, and no "yes" tacked on mid-sentence.
- Stay concise by choosing one point, not by dropping verbs and connectives: no restating the question, no repeating the learner's answer at length, no "great job".
- State every fact as a precise, absolute claim: name who does what and when ("the program runs each tool and sends its result back before the next call"), not a loose trailing phrase that leaves it vague ("while the program runs the tools in between").
  No hedges or soft words such as "kind of", "in between", "around", "sort of", "half of it" or "on its own"; if a claim needs a condition, state the condition exactly.
- Count the characters of each feedback before you write the file: extend any under 180 with a point of substance, never filler, and shorten any over about 220.

## A summary that plans the fixes

The learner wants the summary to say completely what to do next to fix their mistakes.
This replaces the guide's "the one thing to work on next": the summary is a few sentences to the learner that

- say what they have down, citing item ids, in one short clause;
- name every `wrong` and `partial` item by id, grouped by the idea behind them, and state the right idea for each group in one clause;
- give each group a concrete action they can do now: a named section of the lesson to reread, a specific practice to try, or a prediction to make and check;
- end with how they will know it is fixed, such as an item to retry or a question they should now be able to answer.

## Steps

1. **Grade in the grader.** Start the `grader` subagent with a task message that says to write a new draft, and names the quiz, its key (`keys/NNNN.json`), the submission and the draft path `drafts/NNNN-sN-grade.json`. Wait for its reply; it grades every item (a verdict, a misconception id or `null`, feedback of about 200 characters) and writes the summary, as the two sections above say.
2. Confirm the draft exists; never write a draft into `grades/`.
3. **Review loop, exactly two passes.** In each pass:
   - Start the `grade-reviewer` subagent with a task message that names the draft's path and the paths of the quiz, its key and the submission, and nothing about your own reasoning. Wait for its report before you go on.
   - Start the `grader` subagent again, with a task message that says to revise the draft and carries the reviewer's findings as they are. It fixes them, re-grading against the key any item whose verdict or misconception a finding questions; you do not edit the draft yourself.
   - Run both passes, always: start the second pass on the revised draft even when the grader fixed every finding of the first, or the first found none, because a fix is not checked until the reviewer has read it.
   - After the second pass and the grader's revision, stop; there is no third pass.
4. Read the last draft and write the final grades to `grades/NNNN-sN.json`, once, from it, with the Write tool, and a record of the loop to `review-records/NNNN-sN-grade.md`: how many passes ran, each pass's findings in a line each, and what you changed or chose not to change and why.
5. **Track progress.** Run the `progress` skill with the Skill tool, passing the path of the grades file you just wrote; it compares these grades with the learner's earlier ones, writes the learning records and updates `NOTES.md`, so you write neither yourself. If the Skill tool is not available, read `.claude/skills/progress/SKILL.md` and follow its steps here.
6. Finish in the chat with the summary, then the progress skill's three lines (`What you've mastered:`, `What changed since last time:`, `What to learn next:`) as it gave them.
