# The model requests a tool; the program runs it (shaky on q4)

On quiz 0001 (s2) Riley knows the loop (q1), that the model outputs a request naming the tool and arguments (q2), and that the program feeds the result back as the next input (q5).
Still open: M4 (q4 reasoning said the model runs tools itself), M6 (q3: thinks an agent left running will eventually fix a repeated failure, so needs no stopping condition), and tool choice relying on the name alone (q6).

**Evidence:** quiz 0001, submission s2, items q1-q6.

**Implications:** Revisit stopping conditions and tool descriptions before building on them.
