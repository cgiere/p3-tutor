# Maya picked the top-weighted token's value as the head's output

Given weights [0.70, 0.20, 0.10], Maya chose "the value vector of the first token only" (graded M2), even though she described attention as a weighted sum in her q5 answer. She holds both ideas at once, so the next lesson should have her compute a weighted sum of value vectors with real numbers before building on it.

**Evidence:** quiz 0001, submission s1, items q2 (wrong) and q5 (correct).
**Implications:** q3 (why divide by √d_head) was also wrong with no misconception id: she chose "makes scores sum to 1", mixing up the job of softmax and the scaling. q6 was partial: she knows Q, K and V come from separate weight matrices, but not why that matters.
