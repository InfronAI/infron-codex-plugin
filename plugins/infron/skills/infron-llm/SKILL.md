---
name: infron-llm
description: Integrate Infron's OpenAI-compatible LLM APIs, Responses API, provider routing, embeddings, reranking, and batch API. Use for app code changes, SDK setup, streaming, structured outputs, routing controls, and text or multimodal chat completions.
---

# Infron LLM

Use this skill when the user wants text generation, multimodal chat, OpenAI SDK compatibility, Responses API, embeddings, reranking, batch jobs, or provider routing through Infron.

## Chat Completions

Endpoint:

```text
POST https://llm.onerouter.pro/v1/chat/completions
Authorization: Bearer $INFRON_API_KEY
Content-Type: application/json
```

Basic body:

```json
{
  "model": "deepseek/deepseek-v3.2",
  "messages": [
    {"role": "user", "content": "What is the meaning of life?"}
  ]
}
```

Use `stream: true` for SSE streaming. Infron may send SSE comments to keep streams alive; clients should ignore comment frames.

## OpenAI SDK Drop-In

Python:

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://llm.onerouter.pro/v1",
    api_key=os.environ["INFRON_API_KEY"],
)
```

TypeScript:

```typescript
import OpenAI from "openai";

const openai = new OpenAI({
  baseURL: "https://llm.onerouter.pro/v1",
  apiKey: process.env.INFRON_API_KEY,
});
```

When modifying an existing app, reuse its current OpenAI client abstraction if possible and make the base URL configurable.

## Model Selection

Use model IDs from Infron's model marketplace. Examples in the docs include:

- `deepseek/deepseek-v3.2`
- `openai/gpt-4o`
- `google/gemini-3-flash-preview`
- `anthropic/claude-sonnet-4.5`
- `qwen/qwen3-embedding-0.6b`
- `voyage-rerank-2.5`

Do not claim a model is available unless it appears in the user's provided context, live docs, or model marketplace.

## Provider Routing

Infron routes to available providers by default, balancing uptime, price, latency, and throughput. Add a `provider` object only when the user has a concrete routing goal.

Useful fields:

- `order`: provider slugs to try in order, such as `["anthropic", "openai"]`.
- `allow_fallbacks`: keep `true` unless the user explicitly wants one provider only.
- `sort`: prioritize `"price"`, throughput, or latency when supported.
- `preferred_min_throughput`: minimum tokens per second, optionally percentile based.
- `preferred_max_latency`: maximum latency, optionally percentile based.
- `require_parameters`: keep `true` when unsupported parameters would break correctness.
- `data_collection`: use `"deny"` when the user needs stricter data handling.
- `zdr`: set `true` only when the user requires zero-data-retention endpoints.
- `only` / `ignore`: allow or skip specific provider slugs.
- `quantizations`: filter to quantization levels such as `["int4", "int8"]`.

Example:

```json
{
  "model": "deepseek/deepseek-v3.2",
  "messages": [{"role": "user", "content": "Summarize this."}],
  "provider": {
    "sort": "price",
    "allow_fallbacks": true,
    "require_parameters": true
  }
}
```

If `sort` or `order` is set, Infron's default load-balancing strategy is overridden.

## Responses API

Use `POST https://llm.onerouter.pro/v1/responses` for OpenAI Responses-compatible workflows, including tool calling shaped around `input`, `tools`, `tool_choice`, `parallel_tool_calls`, and `usage`.

Prefer Chat Completions for simple drop-in integrations unless the target app already uses Responses API concepts.

## Multimodal Chat

Use `/v1/chat/completions` for text plus image, PDF, or audio inputs when the chosen model supports those modalities.

- Images use `image_url` content parts and may be URL or base64 data URLs.
- PDFs use file content parts when supported.
- Audio uses `input_audio` and base64 content.
- Put text instructions before media parts unless the target model requires otherwise.

## Embeddings

Endpoint:

```text
POST https://llm.onerouter.pro/v1/embeddings
```

Body:

```json
{
  "model": "qwen/qwen3-embedding-0.6b",
  "input": "Text to embed"
}
```

Batch inputs are arrays of strings. Use embeddings for semantic search, RAG retrieval, clustering, classification, recommendations, and anomaly detection.

## Reranking

Endpoint:

```text
POST https://llm.onerouter.pro/v1/rerank
```

Body:

```json
{
  "model": "voyage-rerank-2.5",
  "query": "What is the capital of the United States?",
  "documents": ["Washington, D.C. is the capital.", "Paris is in France."]
}
```

Some examples in the docs also show `/v1/reranker`; prefer `/v1/rerank` unless a specific SDK or user context requires otherwise.

## Batch API

Use `POST https://llm.onerouter.pro/v1/batches` for large asynchronous completion workloads. Use:

- `GET /v1/batches/{batch_id}` to check status or results.
- `POST /v1/batches/{batch_id}/cancel` to cancel.

Do not batch interactive user requests. Use batch only for offline jobs or high-volume workloads.
