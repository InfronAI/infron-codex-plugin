# Infron for Codex

Codex plugin for building against [Infron](https://infron.ai/), a unified AI model marketplace and inference routing platform. The plugin packages Codex skills that teach the agent how to use Infron's OpenAI-compatible LLM APIs, media generation APIs, search APIs, embeddings, reranking, batch requests, routing controls, and authentication model.

This plugin is intentionally declarative. Infron's public documentation exposes HTTP APIs rather than a Codex-ready MCP server, so this package does not ship `.mcp.json` or background services. Codex uses the bundled skills, local shell, and the user's `INFRON_API_KEY` to edit applications, write integration code, and run API probes when asked.

## Install

```bash
codex plugin marketplace add InfronAI/infron-codex-plugin
codex
# /plugins -> Infron -> infron -> Install plugin, then enable it
```

Set an API key in the shell where Codex runs:

```bash
export INFRON_API_KEY="<your Infron API key>"
```

Create keys at <https://infron.ai/dashboard/apiKeys>. Add credits at <https://infron.ai/dashboard/credits> when the API returns `402`.

## What Codex Learns

- Text and multimodal generation through `https://llm.onerouter.pro/v1/chat/completions`
- OpenAI SDK drop-in setup with `base_url` / `baseURL` set to `https://llm.onerouter.pro/v1`
- OpenAI Responses-compatible requests at `https://llm.onerouter.pro/v1/responses`
- Image, video, and audio generation through `https://media.onerouter.pro/v1`
- Search and deepsearch through `https://search.onerouter.pro/v1`
- Embeddings through `/v1/embeddings`, reranking through `/v1/rerank`, and batch requests through `/v1/batches`
- Provider routing controls such as `provider.order`, `allow_fallbacks`, `sort`, `data_collection`, `zdr`, `only`, `ignore`, and latency or throughput preferences

## Layout

```text
.agents/
  plugins/
    marketplace.json
plugins/
  infron/
    .codex-plugin/plugin.json
    README.md
    skills/
      infron-onboard/SKILL.md
      infron-llm/SKILL.md
      infron-media/SKILL.md
      infron-search/SKILL.md
```

## Documentation Source

The plugin content is based on Infron's official LLM-readable documentation at:

<https://infron.ai/llms-full.txt>

## Security

Never commit Infron API keys. Use `INFRON_API_KEY` or the secret management mechanism of the target application. Requests authenticate with `Authorization: Bearer <token>`.
