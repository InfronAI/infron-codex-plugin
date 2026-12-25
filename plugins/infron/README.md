# Infron for Codex

These four skills are self-contained. Codex loads the relevant instructions when working on an Infron integration. The plugin ships no hooks, MCP server or background service.

[Choose a skill by task](https://github.com/InfronAI/infron-codex-plugin#choose-a-skill) · [Installation and tests](https://github.com/InfronAI/infron-codex-plugin#install)

## Endpoint map

Use HTTPS with the `/v1` prefix for HTTP requests. Realtime audio uses WSS. Read `INFRON_API_KEY` from the server environment for authenticated calls. Never send it to output file hosts.

| Skill | Host | Operations |
| --- | --- | --- |
| [infron-onboard](skills/infron-onboard/SKILL.md#choose-the-api-before-choosing-a-model) | `llm.onerouter.pro` | Public model listing and lookup. See also [SDK configuration](skills/infron-onboard/SKILL.md#configure-the-application) and [request, credit and rate limit errors](skills/infron-onboard/SKILL.md#diagnose-the-first-failure). |
| [infron-llm](skills/infron-llm/SKILL.md#choose-a-protocol) | `llm.onerouter.pro` | Chat Completions, Responses and Messages. See [provider routing, multimodal input, streaming, structured output and tool calls](skills/infron-llm/SKILL.md#routing-and-output-handling). |
| [infron-llm](skills/infron-llm/SKILL.md#retrieval-and-classification) | `llm.onerouter.pro` | Embeddings, reranking and Decisions. |
| [infron-llm](skills/infron-llm/SKILL.md#offline-batch) | `llm.onerouter.pro` | Submit a job to `/v1/batch`, poll or cancel by ID and reconcile partial results. |
| [infron-media](skills/infron-media/SKILL.md#asynchronous-tasks) | `media.onerouter.pro` | Image and video generation, guidance on edits and asynchronous audio processing. [Resume by task ID and verify outputs](skills/infron-media/SKILL.md#resume-and-verify-a-task). |
| [infron-media](skills/infron-media/SKILL.md#direct-audio-apis) | `llm.onerouter.pro` | Text-to-speech, file transcription and realtime voice or transcription. |
| [infron-search](skills/infron-search/SKILL.md#find-sources) | `search.onerouter.pro` | Tavily Search, [URL extraction](skills/infron-search/SKILL.md#read-known-pages) and [other standalone providers](skills/infron-search/SKILL.md#other-standalone-providers). |
| [infron-search](skills/infron-search/SKILL.md#answer-with-model-provided-sources) | `llm.onerouter.pro` | Web search in Chat Completions, Responses or Messages on supported models. Inspect the returned citations. |

[Model catalog](https://infron.ai/models) · [Integration guide](https://infron.ai/docs/overview/connect-an-agent-to-infron)
