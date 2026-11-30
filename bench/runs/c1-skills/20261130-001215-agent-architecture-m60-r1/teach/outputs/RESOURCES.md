# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering, Sep 2025)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context engineering, context rot and the attention budget; covers compaction, structured note-taking, sub-agents and just-in-time retrieval. Use for: what to keep in context, what to move out, and why.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history accumulates each turn, what happens at the limit, compaction and context editing. Use for: the mechanics of the window and its cost.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A client-side file directory the model reads and writes through tool calls; your program runs every operation. Use for: how notes persist between sessions and what your code must handle.
- [Paper: "Seven Failure Points When Engineering a Retrieval Augmented Generation System"](https://arxiv.org/pdf/2401.05856)
  Peer-shared case-study paper on where retrieval pipelines break. Use for: reviewing retrieval risks before a design review.

## Wisdom (Communities)

- No community has been vetted yet. Gap: find a moderated forum for building LLM agents (not yet searched).

## Gaps

- A beginner-level, high-trust explainer on embeddings and vector search; the current retrieval source is a research paper.
