# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context, context rot, compaction, note-taking memory, just-in-time retrieval and sub-agents. Use for: what to keep in context and how long-running agents manage it.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how turns accumulate, compaction and context editing, window sizes. Use for: exact rules on what fills the window and what it costs.
- [Docs: "Memory tool" (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How file-based memory across sessions works, and that the application stores the files. Use for: designing what the assistant saves between visits.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://www.anthropic.com/news/contextual-retrieval)
  RAG, chunking, embeddings, BM25, why chunks lose context, retrieval-failure figures, and the note that knowledge bases under 200,000 tokens may not need RAG. Use for: getting the right manual page into context.

## Wisdom (Communities)

- [Claude community page (Discord, Reddit, events)](https://www.claude.com/community)
  Official page linking the developer Discord and subreddit. Use for: asking how others handle memory and retrieval in real assistants once the team has a prototype.
