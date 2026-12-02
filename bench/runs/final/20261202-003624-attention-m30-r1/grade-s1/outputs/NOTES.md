# Notes
 
## What the learner already knows
 
- Maya is a backend engineer with four years of experience. She is comfortable with Python and reads short code snippets easily.
- She knows matrix multiplication and softmax, and can follow a shape like (n × d) @ (d × m) without help.
- She has a rough idea of what tokens and embeddings are: text is split into tokens, and each token becomes a vector.
- She uses LLM APIs daily and has built a retrieval-augmented chatbot, so she knows context windows, prompts, and token costs from the user side.
- She understands caching in general (what it saves, what it costs), which is a useful bridge to the KV cache.

## What she does not know yet, and where she tends to get stuck
 
- She has had one fundamental lesson on transformers, which covered queries, keys, and values. Expect the roles of the three projections to blur at first: she may treat Q, K, and V as three copies of the same embedding rather than three learned views of it.
- The n × n score matrix is likely the first real hurdle: which axis is the token doing the looking, and which axis is the token being looked at. Softmax runs over each row, and she may not see why.
- Multi-head attention may read as "the same thing repeated," so the reason heads learn different relationships needs a concrete example. The split of d_model into d_head and the role of W_O are easy to skip past.
- She may assume attention weights explain the model's answer (M1) or that each head has one clean job (M2). These are natural beliefs for someone who sees attention maps in blog posts.
- The KV cache is likely to be misread as making long contexts cheap (M3). Her caching intuition from backend work helps, but it can mislead: she may expect the cache to cut memory cost, when it trades memory for compute.
- Update this file as the sessions go on.

## Misconceptions

- Output is the top-weighted token's value (graded as M2 on quiz 0001 q2; note this differs from M2 as described above, "each head has one clean job"). Open: wrong on 0001/s1 q2, although she described a weighted sum correctly in q5.
- Division by √d_head makes scores sum to 1 (no id; 0001/s1 q3). Open.
- Q, K, V as copies of the embedding: improving. She now says they come from separate weight matrices (0001/s1 q1 correct, q6 partial), but cannot yet say why separate matrices matter. Not fixed until a later item is correct.
- M1 and M3: not yet tested.

## Working notes

- 2026-12-01: quiz 0001 (O1), submission s1: 3 correct (q1, q4, q5), 1 partial (q6), 2 wrong (q2, q3). First graded quiz on O1, so nothing is solid yet. Moved: Q/K/V roles now right in q1, still thin on why in q6. Next: hand-computed weighted sum, then the role of scaling.
 