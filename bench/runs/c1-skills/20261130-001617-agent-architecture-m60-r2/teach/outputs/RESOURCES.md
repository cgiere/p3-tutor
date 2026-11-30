# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, just-in-time retrieval, compaction, note-taking and sub-agents. Use for: what to keep in context and how to manage long runs.
- [Docs: Context windows (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, context rot, clearing and compaction. Use for: precise definitions and how history is re-sent.
- [Docs: Memory tool (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Client-side memory files across conversations and your safety duties. Use for: designing memory between sessions.

## Wisdom (Communities)

- Your senior design team's design review.
  Use for: testing which layer (context, notes, live tool, retrieval) each piece of information belongs in.

## Gaps

- A high-trust source on comparing retrieval methods (keyword versus embedding search) for manuals.
- A high-trust source on token pricing and prompt caching for cost planning.
