# AgentRouter Integration - Quick Reference (DEPRECATED)

**Status**: Deprecated — AgentRouter integration attempted and later removed (see `docs/design-docs/adr/005-llm-provider-architecture.md`).

This quick reference previously documented the AgentRouter integration plan. AgentRouter proved unsuitable for our environment during validation (authentication issues despite valid token and credits). The integration has been deprecated and AgentRouter references removed from configuration.

Next steps:
- Use direct provider APIs (OpenAI, Anthropic, Google/Gemini, DeepSeek) and set provider-specific environment variables (e.g., `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`).
- See `docs/references/deprecated/agentrouter/llm-provider-integration.md` and `docs/design-docs/adr/005-llm-provider-architecture.md` for guidance on migrating to direct providers and configuring model mappings.

If you need to re-evaluate AgentRouter in the future, restore the original ADR after a fresh integration attempt and validate connectivity in a new environment.
