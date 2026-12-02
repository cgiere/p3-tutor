# Q/K/V roles and soft lookup are solid; output blending and √d_head scaling are not

On quiz 0001 (s1), the learner correctly named the roles of query, key and value, explained that Q, K and V come from separate learned matrices, and described attention as a soft, blended lookup compared with a dictionary. She still chose a single top-weighted value as a head's output (q2, M2) and said the √d_head division makes the weights sum to 1 (q3).
Next lessons can build on the Q/K/V roles. They should first connect her soft-lookup idea to the weighted-sum output with numbers, and explain why scaling stops the softmax saturating.

**Evidence:** quiz 0001, submission s1, items q1, q4, q5, q6 (correct) and q2, q3 (wrong).
