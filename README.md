# Infron for Codex

Four skills for building applications with [Infron](https://infron.ai/). They help your coding agent choose an API, write integration code and diagnose failed requests. Installation needs no API key and leaves your agent's model provider unchanged.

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

| Skill | Try asking |
| --- | --- |
| `infron-onboard` | Which Infron endpoint fits my model, and how should this service handle a 429? |
| `infron-llm` | Add Responses streaming and a test for a stream that ends early. |
| `infron-media` | Resume an Infron video job by task ID. Never submit the job twice. |
| `infron-search` | Extract these URLs with Tavily and report which pages failed. |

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
