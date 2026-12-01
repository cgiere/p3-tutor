# Agent architecture Resources

## Knowledge

- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, clearing, compaction, notes, sub-agents. Use for: anything on managing what the model sees.
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history accumulates, what happens when it fills. Use for: window size, errors and token accounting.
- [Anthropic: Context management](https://claude.com/blog/context-management)
  Memory tool (client-side file notes) and context editing. Use for: designing memory across sessions.
- [Anthropic: Introducing Contextual Retrieval](https://anthropic.com/research/contextual-retrieval)
  Chunking, embeddings, keyword (BM25) search, top-K, and the under-200,000-token skip rule. Use for: how an assistant finds the right manual page.

## Wisdom (Communities)

- [r/LLMDevs (directory listing)](https://thehiveindex.com/communities/r-llmdevs/)
  Developer forum on building with language models. Use for: asking how others store memory and retrieve from documents. Unverified moderation quality.

## Gaps

- No vendor-neutral, high-trust source on RAG chunk sizing found yet.
