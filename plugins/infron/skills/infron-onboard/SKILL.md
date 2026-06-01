---
name: infron-onboard
description: Set up Infron usage in Codex. Use when the user asks to install, configure, authenticate, create keys, diagnose 401/402/429/503 errors, or prepare a project to call Infron's APIs.
---

# Infron Onboard

Use this skill when a user needs to connect a codebase or shell workflow to Infron.

## Core Facts

- Infron uses direct HTTP APIs and OpenAI-compatible SDKs.
- Authentication is a Bearer token from an Infron API key.
- Prefer the environment variable `INFRON_API_KEY` in examples and code.
- The OpenAI-compatible base URL is `https://llm.onerouter.pro/v1`.
- Media generation uses `https://media.onerouter.pro/v1`.
- Search APIs use `https://search.onerouter.pro/v1`.
- This plugin does not provide MCP tools. Do not tell the user to run `codex mcp login` for Infron unless a future `.mcp.json` is added.

## Setup Checklist

1. Tell the user to create an API key at `https://infron.ai/dashboard/apiKeys` if they do not have one.
2. Tell the user to add credits at `https://infron.ai/dashboard/credits` if they see `402`.
3. For local development, use:

   ```bash
   export INFRON_API_KEY="<your Infron API key>"
   ```

4. For application code, wire the key through the app's existing secret system. Never hard-code it.
5. For OpenAI SDK code, set the base URL to `https://llm.onerouter.pro/v1`.

## Minimal Probes

Use curl only when the user asks to test the API or when a failing integration needs diagnosis. Do not print secrets.

```bash
curl https://llm.onerouter.pro/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $INFRON_API_KEY" \
  -d '{
    "model": "deepseek/deepseek-v3.2",
    "messages": [
      {"role": "user", "content": "Say hello in one sentence."}
    ]
  }'
```

## Error Handling

Infron errors use this shape:

```json
{
  "error": {
    "message": "",
    "type": "",
    "param": "",
    "code": 422
  }
}
```

Common status codes:

- `400`: invalid or missing parameters.
- `401`: invalid, disabled, or missing API key.
- `402`: insufficient credits.
- `403`: model moderation requirement or flagged input.
- `408`: timeout.
- `429`: rate limited.
- `502`: chosen model or provider failed.
- `503`: no provider satisfies routing constraints.

When a request has no generated content, recommend a short retry, a different provider, or a different model with recent activity.

## Security Rules

- Never ask the user to paste a key into chat if a local environment variable or secret manager is enough.
- Never commit an Infron key into source control.
- If a key was exposed, tell the user to delete it at `https://infron.ai/dashboard/apiKeys` and create a new key.
- Redact keys from logs and command output.
