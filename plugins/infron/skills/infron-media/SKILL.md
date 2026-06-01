---
name: infron-media
description: Use Infron media generation APIs for image, video, and audio generation. Use when the user asks for Infron image, video, audio, text-to-image, text-to-video, text-to-audio, or generated media integration code.
---

# Infron Media

Use this skill for Infron media generation APIs. Search, deepsearch, and extraction belong to the `infron-search` skill.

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

## Discipline

- Use media endpoints only for media creation workflows.
- For generated media, store returned URLs or task metadata in the app's existing asset pipeline rather than hard-coding temporary links.
- If the user asks for Tavily, Jina, Firecrawl, Perplexity, Exa, Cloudsway, search, deepsearch, or extraction, use `infron-search` instead.
