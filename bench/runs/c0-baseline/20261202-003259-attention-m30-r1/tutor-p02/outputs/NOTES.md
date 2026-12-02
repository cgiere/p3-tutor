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
- Confirmed M1 (2026-12-01): she proposed debugging bad chatbot answers by reading attention weights and treating the most-attended tokens as the cause. Corrected in chat: attention weights show where a head read from, not what caused the output. Suggested leave-one-out on retrieved chunks as a check she can run on her RAG bot. Still to confirm that the correction landed; a lesson on this is worth offering.
- Update this file as the sessions go on.
 