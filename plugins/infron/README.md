# Infron for Codex

This Codex plugin teaches Codex how to integrate with Infron using the official API surface documented at <https://infron.ai/llms-full.txt>.

## API Bases

| Area | Base or endpoint |
|---|---|
| OpenAI-compatible LLM API | `https://llm.onerouter.pro/v1` |
| Chat completions | `https://llm.onerouter.pro/v1/chat/completions` |
| Responses API | `https://llm.onerouter.pro/v1/responses` |
| Embeddings | `https://llm.onerouter.pro/v1/embeddings` |
| Rerank | `https://llm.onerouter.pro/v1/rerank` |
| Batches | `https://llm.onerouter.pro/v1/batches` |
| Image generation | `https://media.onerouter.pro/v1/images/generations` |
| Video generation | `https://media.onerouter.pro/v1/videos/generations` |
| Audio generation | `https://media.onerouter.pro/v1/audios/generations` |
| Search APIs | `https://search.onerouter.pro/v1` |

## Authentication

Use an Infron API key as a Bearer token:

```bash
export INFRON_API_KEY="<your key>"
```

In code, send:

```http
Authorization: Bearer <token>
Content-Type: application/json
```

Do not commit keys. Create keys at <https://infron.ai/dashboard/apiKeys>.

## Skills

- `infron-onboard`: setup, credentials, billing, errors, and security.
- `infron-llm`: chat completions, OpenAI SDK drop-in usage, Responses API, routing, embeddings, reranking, and batch jobs.
- `infron-media`: image, video, audio, and generated media request patterns.
- `infron-search`: Tavily, Jina, Firecrawl, Perplexity, Exa, Cloudsway, search, deepsearch, and extraction.

## Notes for Maintainers

Infron currently documents direct HTTP and SDK-compatible APIs. This plugin therefore has no `.mcp.json`. If Infron later publishes a Codex-compatible MCP endpoint, add `.mcp.json`, set `mcpServers` in `.codex-plugin/plugin.json`, and update the onboarding skill accordingly.
