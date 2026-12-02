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
- Quiz 0001 (s1): she knows the Q/K/V roles and that they come from separate learned matrices. She explains attention as a soft lookup that returns a weighted blend. She also computed the √d_head scaling correctly.
- Quiz 0001 gaps: she picked "the top-weighted token's value" as the head's output (q2, M2 in the key), so the weighted sum needs reinforcing even though she described it well in words. She also thinks the √d_head division makes weights sum to 1 (q3), when it keeps dot products from saturating the softmax.
- Update this file as the sessions go on.
 