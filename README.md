# Infron for Codex

Four skills for building applications with [Infron](https://infron.ai/). They help your coding agent choose an API, write integration code and diagnose failed requests. Installation needs no API key and leaves your agent's model provider unchanged.

[Install](#install) · [Choose a skill](#choose-a-skill) · [Make a live request](#make-a-live-request)

## Install

Use a Codex CLI with plugin support. Check `codex plugin marketplace list` first. If `infron` is already configured, verify its source and follow the update instructions below.

```sh
codex plugin marketplace add InfronAI/infron-codex-plugin
codex plugin add infron@infron
codex plugin list --marketplace infron --json
```

Confirm `infron@infron` is installed and enabled. If your CLI has the marketplace command but lacks `plugin add`, use `/plugins` in Codex to install and enable Infron. Start a new session and try this offline check.

> Use infron-onboard to explain which Infron skill handles embeddings. Do not call an API or read secrets.

The expected skill is `infron-llm`. See the [four skills and endpoint map](plugins/infron/README.md).

### Update or remove

For a Git marketplace following the default branch, refresh the source and check the installed version. This repository packages **0.2.0**. If you pinned an older commit with `--ref`, review the new commit before changing the pin. If installation remains on an old version after refresh, reinstall the plugin from the refreshed marketplace.

```sh
codex plugin marketplace upgrade infron
codex plugin list --marketplace infron --json
```

To uninstall, run `codex plugin remove infron@infron`. Remove the marketplace separately with `codex plugin marketplace remove infron` if you no longer need it. Restart Codex after changes. See [Codex plugin setup](https://developers.openai.com/plugins/build/plugins).

## Choose a skill

[Setup and errors](#infron-onboard) · [Inference and Batch](#infron-llm) · [Media and speech](#infron-media) · [Web search](#infron-search)

Each task links to the relevant section in this repository. Try the prompts below without making live requests.

### [infron-onboard](plugins/infron/skills/infron-onboard/SKILL.md)

| Task | What the skill shows |
| --- | --- |
| [Choose an endpoint and model](plugins/infron/skills/infron-onboard/SKILL.md#choose-the-api-before-choosing-a-model) | Gateway URLs, the public model list and a Python lookup by exact ID. Check task suffixes, inputs, outputs and limits. |
| [Configure a server](plugins/infron/skills/infron-onboard/SKILL.md#configure-the-application) | Bearer authentication with `INFRON_API_KEY` and the OpenAI SDK base URL for Python or TypeScript. |
| [Diagnose a rejected request](plugins/infron/skills/infron-onboard/SKILL.md#diagnose-the-first-failure) | Check parameters (400, 422), keys (401), credits and team budgets (402), permissions (403) or routes (404, 405). |
| [Handle rate limits and timeouts](plugins/infron/skills/infron-onboard/SKILL.md#diagnose-the-first-failure) | Honor `Retry-After` on 429. Check logs and existing jobs before retrying a 408, 5xx or lost connection. |

> Use infron-onboard. Review my Python client for a duplicated `/v1` and add a mocked 429 test. Leave credentials untouched.

### [infron-llm](plugins/infron/skills/infron-llm/SKILL.md)

| Task | What the skill shows |
| --- | --- |
| [Use Chat Completions](plugins/infron/skills/infron-llm/SKILL.md#choose-a-protocol) | Python example using `messages` and reading `choices[].message`. |
| [Use the Responses API](plugins/infron/skills/infron-llm/SKILL.md#choose-a-protocol) | TypeScript example with `input`, completion status and `output_text`. |
| [Use Anthropic Messages](plugins/infron/skills/infron-llm/SKILL.md#choose-a-protocol) | The `anthropic-version` header, required fields, typed content blocks and `stop_reason`. |
| [Route requests to providers](plugins/infron/skills/infron-llm/SKILL.md#routing-and-output-handling) | JSON example for price sorting. Guidance on latency, throughput, provider order, fallbacks and zero data retention. |
| [Ask about an image, file or recording](plugins/infron/skills/infron-llm/SKILL.md#routing-and-output-handling) | Multimodal input types for Chat and model compatibility checks. |
| [Stream a response](plugins/infron/skills/infron-llm/SKILL.md#routing-and-output-handling) | How to read server-sent events, detect errors after HTTP 200 and recognize an incomplete stream. |
| [Validate structured output](plugins/infron/skills/infron-llm/SKILL.md#routing-and-output-handling) | Schema checks and separate handling for refusals. |
| [Handle tool calls](plugins/infron/skills/infron-llm/SKILL.md#routing-and-output-handling) | Permission checks, matching results to call IDs across protocols and avoiding duplicate actions. |
| [Create embeddings](plugins/infron/skills/infron-llm/SKILL.md#retrieval-and-classification) | JSON example plus checks for vector dimensions and input indices. |
| [Rerank documents](plugins/infron/skills/infron-llm/SKILL.md#retrieval-and-classification) | JSON example with `top_n` and instructions for mapping results back to source documents. |
| [Classify a case with Decisions](plugins/infron/skills/infron-llm/SKILL.md#retrieval-and-classification) | Required `state` and `questions` fields and how to validate a returned choice. |
| [Run an offline Batch job](plugins/infron/skills/infron-llm/SKILL.md#offline-batch) | JSON example for `/v1/batch`. Poll, resume or cancel a job and match partial JSONL results by `custom_id`. |

> Use infron-llm. Write a Batch result parser. Use local fixtures to test a success, a failure and a missing result.

### [infron-media](plugins/infron/skills/infron-media/SKILL.md)

| Task | What the skill shows |
| --- | --- |
| [Generate an image](plugins/infron/skills/infron-media/SKILL.md#asynchronous-tasks) | Text-to-image JSON example and the image task status endpoint. |
| [Generate a video](plugins/infron/skills/infron-media/SKILL.md#asynchronous-tasks) | Text-to-video JSON example with duration, aspect ratio, resolution and audio settings. |
| [Edit media or use reference assets](plugins/infron/skills/infron-media/SKILL.md#asynchronous-tasks) | What to check for uploads, input order and model-specific fields, with links to the editing guides. |
| [Merge audio clips](plugins/infron/skills/infron-media/SKILL.md#asynchronous-tasks) | Submission and polling routes for asynchronous audio processing. |
| [Resume a media task](plugins/infron/skills/infron-media/SKILL.md#resume-and-verify-a-task) | Save `data.task_id`, poll without resubmitting, handle failures and verify temporary downloads. |
| [Convert text to speech](plugins/infron/skills/infron-media/SKILL.md#direct-audio-apis) | JSON example for speech synthesis. Read audio bytes directly without polling. |
| [Transcribe an audio file](plugins/infron/skills/infron-media/SKILL.md#direct-audio-apis) | Multipart `file` and `model` fields and response format checks. |
| [Add realtime voice or live transcription](plugins/infron/skills/infron-media/SKILL.md#direct-audio-apis) | Server-side WebSocket setup and when to set `intent=transcription`. |

> Use infron-media. Resume a video job from a saved task ID. Mock the status endpoint and assert that the client never submits a second job.

### [infron-search](plugins/infron/skills/infron-search/SKILL.md)

| Task | What the skill shows |
| --- | --- |
| [Find sources for a query](plugins/infron/skills/infron-search/SKILL.md#find-sources) | Tavily Search JSON example and how to keep URLs with snippets. |
| [Extract text from known URLs](plugins/infron/skills/infron-search/SKILL.md#read-known-pages) | Tavily Extract JSON example and how to reconcile `results` with `failed_results`. |
| [Use another standalone search provider](plugins/infron/skills/infron-search/SKILL.md#other-standalone-providers) | Paths and fields for Firecrawl, Perplexity, Exa, Jina deep search and Cloudsway. Check the [catalog](https://infron.ai/models) for availability. |
| [Get a model answer with web citations](plugins/infron/skills/infron-search/SKILL.md#answer-with-model-provided-sources) | Web search options for Chat Completions, Responses and Messages, plus citation checks. |

> Use infron-search. Test Tavily Extract with a mock response where one URL fails. Keep the successful pages and report the failed URL.

### Other Infron features

The four skills cover common integrations. For topics without a bundled walkthrough, see the Infron guides to [BYOK](https://infron.ai/docs/routing-and-gateway/byok), [prompt caching](https://infron.ai/docs/features/prompt-caching), [request previews](https://infron.ai/docs/models-and-providers-apis/sandbox-api/request-preview), [usage and cost reporting](https://infron.ai/docs/billing-apis/usage-and-cost/overview) and the [Analytics API](https://infron.ai/docs/billing-apis/analytics-api/query-analytics-data).

## Make a live request

Only live authenticated calls need an Infron key. Create one for the intended team in [API Keys](https://infron.ai/dashboard/apiKeys). Configure `INFRON_API_KEY` in your server environment or secret manager. Keep the value out of chat, client-side code, logs and Git.

Check the exact model and task suffix in [Models](https://infron.ai/models), then review pricing and [billing](https://infron.ai/dashboard/credits). Live requests can cost credits. A public model listing does not guarantee access for your key.

## Development

Run the offline checks with Python 3.10 or later from the repository root.

```sh
python3 -m unittest discover -s tests -v
```

Use the [Infron API guides](https://infron.ai/docs/overview/connect-an-agent-to-infron) and [documentation index](https://infronai.gitbook.io/docs/llms.txt) when updating examples. The tests check packaged files and request shapes offline. They do not verify live availability.

[MIT License](LICENSE)
