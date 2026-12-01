# Misconception M4: believes the model runs the tools itself

On quiz 0001 Riley said the model opens the booking system (q2) and "runs the 3 tools itself" in one call (q4, answered 1 instead of 4).
Riley knows the loop in outline (record 0002) but not who does what in it: the model only writes a request, the program runs the tool, and each step is a separate model call.
Lessons on context and memory depend on this, because what the model sees is whatever the program puts in each call.

**Evidence:** quiz 0001, submission s1, items q2 and q4.

**Implications:** Re-teach the model-versus-program split before context and memory, with a per-call table. Retry q2 and q4 afterwards. It is not fixed until an item that tests it comes back correct.
