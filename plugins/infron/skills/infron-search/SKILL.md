---
name: infron-search
description: Use Infron search, deepsearch, and extraction APIs. Use when the user asks for Tavily, Jina, Firecrawl, Perplexity, Exa, Cloudsway, web search, deepsearch, crawl, or extract integration code.
---

# Infron Search

Use this skill for Infron's search-family APIs. Image, video, and audio generation belong to the `infron-media` skill.

## Search Base

Search APIs use:

```text
https://search.onerouter.pro/v1
```

Authentication is an Infron API key. Send it as a Bearer token unless a provider-specific SDK requires its own key parameter:

```http
Authorization: Bearer <token>
Content-Type: application/json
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

client = TavilyClient(
    api_key=os.environ["INFRON_API_KEY"],
    api_base_url="https://search.onerouter.pro/v1/tavily",
)
response = client.search("Who is Leo Messi?")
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
- If the user asks to generate image, video, or audio assets, use `infron-media` instead.
