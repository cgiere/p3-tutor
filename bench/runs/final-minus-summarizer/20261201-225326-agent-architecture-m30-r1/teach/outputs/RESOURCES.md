# Agent architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context, context rot, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: what to keep in context and how to keep it small.
- [Claude docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Client-side file memory that persists between sessions, with a security checklist. Use for: designing what the assistant saves between visits.
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window; tool-result clearing and compaction. Use for: cost and limits per request.
- [Anthropic Engineering: "Contextual Retrieval"](https://www.anthropic.com/engineering/contextual-retrieval)
  RAG primer (chunks, embeddings, BM25), why chunks lose context, and when a knowledge base under about 200,000 tokens needs no RAG. Use for: finding the right page in a long manual.

## Wisdom (Communities)

- [Claude Community page (Discord, subreddit, local events)](https://www.claude.com/community)
  Anthropic's hub linking its developer Discord and meetups. Use for: asking builders how they handle memory and retrieval. The learner has not opted out of communities.

## Gaps

- A vendor-neutral, well-moderated community for agent builders; not yet found.
