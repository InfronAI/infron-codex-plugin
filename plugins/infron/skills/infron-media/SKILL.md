---
name: infron-media
description: Integrate Infron image, video and audio generation, recover media tasks by ID, or add speech synthesis, file transcription and realtime voice through Infron.
---

# Infron media

Choose by output and delivery mode. For questions about the contents of an image or recording in a conversation, check multimodal support in `infron-llm`. For generation, verify the exact task suffix and parameter types in the model's [API Reference](https://infron.ai/models).

Keep `INFRON_API_KEY` on the server. Use `Authorization: Bearer <key>` for Infron. Each submission can incur a charge. For code changes, mock the submit and result responses. Run live only when requested, within the requested scope and budget.

## Asynchronous tasks

| Output | POST on `https://media.onerouter.pro` | GET on the same host |
| --- | --- | --- |
| Image | `/v1/images/generations` | `/v1/images/tasks/{task_id}` |
| Video | `/v1/videos/generations` | `/v1/videos/tasks/{task_id}` |
| Audio processing, such as [merging clips](https://infron.ai/docs/media-apis/audio-apis/merge-audio-files-asynchronously) | `/v1/audios/generations` | `/v1/audios/tasks/{task_id}` |

`POST https://media.onerouter.pro/v1/images/generations`

```json
{
  "model": "openai/gpt-image-2/text-to-image",
  "prompt": "A paper sailboat in a shallow pond, photographed from above."
}
```

`POST https://media.onerouter.pro/v1/videos/generations`

```json
{
  "model": "google/veo3.1/text-to-video",
  "prompt": "A paper sailboat drifts through a patch of reflected sunlight.",
  "duration": "4s",
  "aspect_ratio": "16:9",
  "resolution": "720p",
  "generate_audio": false
}
```

Duration units and source fields vary. For [edits](https://infron.ai/docs/media-apis/api-guides/generate-and-transform-images) or [reference video](https://infron.ai/docs/media-apis/api-guides/generate-and-edit-video), check the model's required image count, order and field names. Use authorized assets and the supported [upload method](https://infron.ai/docs/media-apis/advanced-features/upload-files).

### Resume and verify a task

1. If an ID already exists, go directly to its GET route. Otherwise submit once, check HTTP and application errors, then persist `data.task_id` with the kind, model and request ID. If acknowledgement is lost, check [Logs](https://infron.ai/dashboard/logs) before considering another submission.
2. Encode the task ID as a path segment. Poll the matching GET with the same team key. Check that the ID matches. For `created`, `in_progress` or `processing`, wait between polls, honor `Retry-After` and set a deadline. On timeout, keep the ID for later checks. Stop for an unknown state and inspect the response.
3. On `failed`, surface a redacted `data.fail_reason`. On `completed`, require usable `data.outputs`. Fetch temporary HTTPS links promptly with a separate client that sends no Infron credentials. Check the file type and content before reporting success. If a link expired, recheck the task first.

See [task states and outputs](https://infron.ai/docs/media-apis/api-guides/overview).

## Direct audio APIs

For [speech synthesis](https://infron.ai/docs/media-apis/audio-apis/speech-api), submit JSON and read audio bytes directly. Check HTTP status and content type before saving the file. Parse a JSON error separately. No task polling is needed for this response.

`POST https://llm.onerouter.pro/v1/audio/speech`

```json
{
  "model": "openai/gpt-4o-mini-tts/text-to-audio",
  "input": "The next ferry leaves at noon.",
  "voice": "alloy",
  "response_format": "mp3"
}
```

- [File transcription](https://infron.ai/docs/media-apis/audio-apis/transcriptions-api) uses `POST https://llm.onerouter.pro/v1/audio/transcriptions` with multipart `file` and `model` fields. Let the client set the boundary. Check the requested output format before parsing.
- [Realtime voice](https://infron.ai/docs/media-apis/audio-apis/realtime-api) uses `wss://llm.onerouter.pro/v1/realtime?model={encoded_id}`. For live transcription include `intent=transcription`. Open the socket server-side with the Bearer header and handle session events, errors and disconnects.
