---
name: infron-llm
description: Build and debug Infron Chat Completions, Responses, Anthropic Messages, routing, tool calls, streaming, structured output, embeddings, reranking, Decisions and offline Batch integrations.
---

# Infron text and inference APIs

Keep the application's existing protocol. Check the exact model ID and capabilities in [Models](https://infron.ai/models). All examples assume server-side `INFRON_API_KEY`, HTTPS Bearer authentication and JSON. Examples illustrate request shapes. Use mocked responses for development unless a live request is requested.

## Choose a protocol

| POST on `https://llm.onerouter.pro` | Input | Read on success |
| --- | --- | --- |
| [`/v1/chat/completions`](https://infron.ai/docs/llm-apis/openai-compatible-api/overview) | `model`, `messages` | `choices[].message`, including `tool_calls`, and `finish_reason` |
| [`/v1/responses`](https://infron.ai/docs/llm-apis/openresponses-api/overview) | `model`, `input` as text or typed items | Inspect `status`, `error` and `incomplete_details`. Walk all `output` items for message text, refusals and function calls. |
| [`/v1/messages`](https://infron.ai/docs/llm-apis/anthropic-compatible-api/overview) | `model`, `max_tokens`, `messages` and header `anthropic-version: 2023-06-01` | Typed `content` blocks and `stop_reason` |

Use the existing OpenAI SDK with the base path ending in `/v1`. The following Python example uses the `openai` package. Set `INFRON_MODEL` to a Chat Completions model ID.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://llm.onerouter.pro/v1",
    api_key=os.environ["INFRON_API_KEY"],
    timeout=60,
    max_retries=0,
)
reply = client.chat.completions.create(
    model=os.environ["INFRON_MODEL"],
    messages=[{"role": "user", "content": "Name a moon of Mars."}],
)
print(reply.choices[0].message.content)
```

For TypeScript on the server, use the `openai` package in an ES module. This example needs a Responses-compatible model.

```typescript
import OpenAI from "openai";

const apiKey = process.env.INFRON_API_KEY;
const model = process.env.INFRON_MODEL;
if (!apiKey || !model) throw new Error("Set INFRON_API_KEY and INFRON_MODEL");
const client = new OpenAI({
  baseURL: "https://llm.onerouter.pro/v1",
  apiKey,
  timeout: 60_000,
  maxRetries: 0,
});
const reply = await client.responses.create({ model, input: "Name a moon of Mars." });
if (reply.status !== "completed" || !reply.output_text) {
  throw new Error("Expected a completed text response");
}
console.log(reply.output_text);
```

## Routing and output handling

`POST https://llm.onerouter.pro/v1/chat/completions`

```json
{
  "model": "openai/gpt-4o-mini",
  "messages": [{"role": "user", "content": "Name a moon of Mars."}],
  "provider": {"sort": "price", "require_parameters": true}
}
```

- Omit `provider` to keep default balancing. In Python pass extra JSON fields with `extra_body={"provider": ...}`. For [routing](https://infron.ai/docs/routing-and-gateway/inference-provider-routing), `sort` (price, latency or throughput) and `order` override default balancing. An order is a preference. Use exact provider slugs and `allow_fallbacks: false` to stay within an ordered list.
- Preserve `only`, `ignore`, `data_collection`, `zdr`, region and quantization constraints. Check eligible routes before changing anything on a 503. `preferred_min_throughput` (tokens/s) and `preferred_max_latency` (seconds) are preferences.
- For [multimodal input](https://infron.ai/docs/features/multimodal-input), check both the protocol and the model. Chat can use `image_url`, `file` or `input_audio` parts where supported. For schema output, use the protocol's schema field and validate the decoded value. Handle refusals separately.
- On [SSE streams](https://infron.ai/docs/llm-apis/api-guides/streaming), ignore comments, parse complete events and accumulate deltas. Check for errors even after HTTP 200. Expect `[DONE]` for Chat, `response.completed` for a successful Responses stream or `message_stop` for Messages. Treat premature EOF as incomplete.
- Validate [tool calls](https://infron.ai/docs/features/tool-calling) and permissions before execution. Keep the prior assistant output and match each result by ID. Chat uses `role: tool` with `tool_call_id`, Responses uses `function_call_output` with `call_id` and Messages uses a `tool_result` block with `tool_use_id`. Avoid replaying side effects on reconnect.

## Retrieval and classification

`POST https://llm.onerouter.pro/v1/embeddings`

```json
{"model": "qwen/qwen3-embedding-0.6b", "input": ["Phobos", "Deimos"]}
```

Map `data[].index` to the input. Check embedding dimensions and use the same embedding model and settings for documents and queries.

`POST https://llm.onerouter.pro/v1/rerank`

```json
{
  "model": "qwen/qwen3-reranker-0.6b",
  "query": "Which is a moon of Mars?",
  "documents": ["Europa orbits Jupiter.", "Phobos orbits Mars."],
  "top_n": 1
}
```

Skip empty candidate lists. Map each `results[].index` to the original document, checking bounds before use. See [embeddings and reranking](https://infron.ai/docs/overview/quickstart/embedding).

For [Decisions](https://infron.ai/docs/llm-apis/decisions-api/classify-a-case-with-the-decisions-api), post a decision model, `state` and named `questions` to `/v1/decisions`. A `choice` question needs `instructions` and a `criteria` map. Validate each returned choice against its allowed keys before acting.

## Offline Batch

`POST https://llm.onerouter.pro/v1/batch`

```json
{
  "model": "infron-batch/deepseek-v4.1-flash",
  "requests": [
    {"custom_id": "a", "body": {"messages": [{"role": "user", "content": "Translate red into French."}]}},
    {"custom_id": "b", "body": {"messages": [{"role": "user", "content": "Translate blue into French."}]}}
  ]
}
```

1. Use one [Batch model](https://infron.ai/models?tab=batch) per job. Give each row a unique `custom_id` and a JSON object in `body`. Omit provider routing.
2. Save the top-level `id`. Poll `GET /v1/batch/{id}` about every 10 seconds with a deadline and respect `Retry-After`. Resume existing work after a timeout. If the submission response was lost, check `GET /v1/batch` first. Only cancel on request via `POST /v1/batch/{id}/cancel`.
3. On `completed`, `failed` or `cancelled`, inspect counts and any partial results. Fetch the temporary HTTPS `result_url` without the gateway key. Decompress gzip JSONL and reconcile every `custom_id`, including failures and missing rows. Keep successes when retrying a subset. See the [Batch guide](https://infron.ai/docs/overview/quickstart/batch).
