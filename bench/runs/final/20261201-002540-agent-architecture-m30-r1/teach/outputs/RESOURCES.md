# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context, context rot, compaction, note-taking memory, just-in-time retrieval and sub-agents. Use for: what goes in the context window and how to keep it small.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How a file-based memory works: the model asks, the application runs the file commands. Use for: designing what the assistant saves between sessions.
- [Article: "Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Why chunks lose context, embeddings plus BM25, and when to skip retrieval (knowledge base under about 200,000 tokens). Use for: finding the right page in long manuals.

## Wisdom (Communities)

- Local: the senior design team's faculty advisor and design reviews.
  Use for: defending the memory and retrieval choices before the sponsor.

## Gaps

- A vetted online community for agent builders; none verified yet.
