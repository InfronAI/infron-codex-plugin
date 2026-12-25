# Infron for Codex

These four skills are self-contained. Codex loads the relevant instructions when working on an Infron integration. The plugin ships no hooks, MCP server or background service.

| Skill | Host | Operations |
| --- | --- | --- |
| [infron-onboard](skills/infron-onboard/SKILL.md) | `llm.onerouter.pro` | Public model list and lookup, server configuration, billing and diagnostics |
| [infron-llm](skills/infron-llm/SKILL.md) | `llm.onerouter.pro` | Chat Completions, Responses, Messages, provider routing, embeddings, reranking, Decisions and `/v1/batch` |
| [infron-media](skills/infron-media/SKILL.md) | `media.onerouter.pro` | Submit and resume image, video and audio jobs |
| [infron-media](skills/infron-media/SKILL.md) | `llm.onerouter.pro` | Speech, file transcription and realtime voice |
| [infron-search](skills/infron-search/SKILL.md) | `search.onerouter.pro` | Standalone provider search and URL extraction |

Use HTTPS with the `/v1` prefix, or WSS for realtime audio. Read `INFRON_API_KEY` from the server environment for authenticated calls. Never send it to output file hosts.

[Model catalog](https://infron.ai/models) · [Integration guide](https://infron.ai/docs/overview/connect-an-agent-to-infron) · [Installation and tests](https://github.com/InfronAI/infron-codex-plugin#install)
