# Agent architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, attention budget, just-in-time retrieval, compaction, structured note-taking, sub-agents. Use for: what to keep in context, memory across long tasks (objective O3).
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How turns accumulate, what counts toward the limit, compaction and context editing. Use for: what the model sees on each call, token and cost reasoning.
- [Anthropic Engineering: "Contextual Retrieval"](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, BM25, reranking, results, and the guidance to skip RAG under about 200,000 tokens. Use for: how the assistant finds the right manual page.

## Wisdom (Communities)

- Local: the senior design team's design reviews and the makerspace staff.
  Use for: deciding which facts must be exact (training status, bookings) and testing the design against real student questions.

## Gaps

- No source yet for the tool-description and workflow-versus-agent objectives.
- No vetted online community found yet for agent builders; only local ones are listed.
