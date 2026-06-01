---
name: infron-media-search
description: Use Infron's media generation, search, deepsearch, extract, image/video/audio generation, and multimodal input APIs. Use when the user asks for Infron image, video, audio, Tavily, Jina, Firecrawl, Perplexity, Exa, Cloudsway, or search integration code.
---

# Infron Media And Search

Use this skill for Infron's media APIs and search-family APIs.

## Media Base

Media generation uses:

```text
https://media.onerouter.pro/v1
```

Authentication is an Infron API key. Official examples show the `Authorization` header as the key value; use Bearer-token style when following the general Infron authentication guide unless a specific endpoint or SDK requires otherwise:

```http
Authorization: Bearer <token>
Content-Type: application/json
```

## Image Generation

Endpoint:

```text
POST https://media.onerouter.pro/v1/images/generations
```

Body:

```json
{
  "model": "openai/gpt-image-2/text-to-image",
  "prompt": "A cute baby sea otter"
}
```

## Video Generation

Endpoint:

```text
POST https://media.onerouter.pro/v1/videos/generations
```

Body:

```json
{
  "model": "google/veo3.1/text-to-video",
  "prompt": "A cute baby sea otter"
}
```

Media tasks may be asynchronous. When a response returns a task ID or status URL, poll according to the response fields rather than inventing endpoint names.

## Audio Generation

Endpoint:

```text
POST https://media.onerouter.pro/v1/audios/generations
```

Body:

```json
{
  "model": "openai/gpt-4o-mini-tts/text-to-audio",
  "prompt": "A cute baby sea otter"
}
```

## Search Base

Search APIs use:

```text
https://search.onerouter.pro/v1
```

Use the user's selected provider when they specify one. If they do not, pick the narrowest fit:

- Tavily for general web search through the Tavily SDK.
- Jina for deepsearch-style chat completions.
- Firecrawl for crawl/search extraction.
- Perplexity for search answer generation with filters.
- Exa for large-scale neural or news search.
- Cloudsway for smart search with freshness and content controls.

## Tavily

Base URL:

```text
https://search.onerouter.pro/v1/tavily
```

Python pattern:

```python
from tavily import TavilyClient

tavily_client = TavilyClient(
    api_key=os.environ["INFRON_API_KEY"],
    api_base_url="https://search.onerouter.pro/v1/tavily",
)
response = tavily_client.search("Who is Leo Messi?")
```

## Jina

Endpoint:

```text
POST https://search.onerouter.pro/v1/chat/completions
```

Body:

```json
{
  "model": "jina-deepsearch-v1",
  "messages": [
    {"role": "user", "content": "What's the latest blog post from Jina AI?"}
  ],
  "stream": true
}
```

## Firecrawl

Endpoint:

```text
POST https://search.onerouter.pro/v1/firecrawl
```

Body:

```json
{
  "model": "firecrawl-search",
  "query": "who is Leo Messi?"
}
```

## Perplexity

Endpoint:

```text
POST https://search.onerouter.pro/v1/perplexity
```

Useful fields include:

- `query`
- `max_results`
- `search_domain_filter`
- `max_tokens_per_page`
- `country`
- `search_recency_filter`
- `search_after_date`
- `search_before_date`

## Exa

Endpoint:

```text
POST https://search.onerouter.pro/v1/exa
```

Useful fields include:

- `query`
- `additionalQueries`
- `type`
- `category`
- `userLocation`
- `numResults`
- `excludeDomains`
- crawl and published date windows
- `includeText`
- `excludeText`
- `context`
- `moderation`

## Cloudsway

Endpoint:

```text
POST https://search.onerouter.pro/v1/cloudsway
```

Useful fields include:

- `q`
- `count`
- `offset`
- `freshness`
- `sites`
- `enableContent`
- `contentType`
- `contentTimeout`
- `mainText`

## Discipline

- Do not use web-search APIs for facts already present in local files unless the user asks for current external information.
- When the user needs current facts, prefer Infron search integrations only if the project is explicitly being built around Infron. Otherwise use Codex's available browsing tools according to host policy.
- For generated media, store returned URLs or task metadata in the app's existing asset pipeline rather than hard-coding temporary links.
