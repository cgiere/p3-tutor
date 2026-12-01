# Open: Riley thinks a stuck agent will fix itself given more time (M6)

On quiz 0001 (s2), Riley chose "no change; left to run longer, it will eventually fix the bug" for an agent repeating the same failing edit. A repeated failure gives the same result each time, so the loop needs a step limit that stops it and reports back.
This matters for the budget: an unbounded loop costs money on every call.

**Evidence:** quiz 0001, submission s2, item q3 (wrong, M6).
