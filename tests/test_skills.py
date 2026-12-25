"""Offline checks for the four standalone Infron skills and their examples."""

import io
import json
import os
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugins/infron/skills"
NAMES = {"infron-onboard", "infron-llm", "infron-media", "infron-search"}


def read_skill(name):
    return (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")


def requests_in(name):
    source = read_skill(name)
    pairs = re.findall(r"`POST (https://[^\s`]+)`\s+```json\n(.*?)\n```", source, re.S)
    if len(pairs) != source.count("```json") or len(dict(pairs)) != len(pairs):
        raise ValueError(f"Expected one JSON example per endpoint in {name}")
    return {url: json.loads(body) for url, body in pairs}


def python_example(name):
    (code,) = re.findall(r"```python\n(.*?)\n```", read_skill(name), re.S)
    return compile(code, name, "exec")


class SkillsTest(unittest.TestCase):
    def test_discovery(self):
        self.assertEqual({p.parent.name for p in SKILLS.glob("*/SKILL.md")}, NAMES)
        for name in NAMES:
            with self.subTest(name=name):
                start, header, body = read_skill(name).split("---\n", 2)
                self.assertEqual(start, "")
                fields = dict(line.split(": ", 1) for line in header.splitlines())
                self.assertEqual(fields["name"], name)
                self.assertTrue(0 < len(fields["description"]) <= 1024)
                self.assertTrue(body.strip())

    def test_public_lookup_without_key(self):
        record = {"id": "openai/gpt-4o-mini", "category_type": "LLM"}
        with patch("urllib.request.urlopen") as get, patch("builtins.print"):
            get.return_value = io.BytesIO(json.dumps(record).encode())
            exec(python_example("infron-onboard"), {})
            get.assert_called_once_with("https://llm.onerouter.pro/v1/models/" + record["id"], timeout=15)
            get.return_value = io.BytesIO(b'{"id":"another-model"}')
            with self.assertRaises(ValueError):
                exec(python_example("infron-onboard"), {})

    def test_python_sdk_request(self):
        sdk = Mock()
        create = sdk.OpenAI.return_value.chat.completions.create
        create.return_value.choices = [Mock()]
        env = {"INFRON_API_KEY": "test-only", "INFRON_MODEL": "test/model"}
        with patch.dict(sys.modules, openai=sdk), patch.dict(os.environ, env, clear=True), patch("builtins.print"):
            exec(python_example("infron-llm"), {})
        options = sdk.OpenAI.call_args.kwargs
        self.assertEqual(options["api_key"], env["INFRON_API_KEY"])
        self.assertEqual(options["base_url"], "https://llm.onerouter.pro/v1")
        self.assertEqual(create.call_args.kwargs["model"], env["INFRON_MODEL"])
        self.assertTrue(create.call_args.kwargs["messages"])

    def test_llm_and_batch_requests(self):
        base = "https://llm.onerouter.pro/v1"
        bodies = requests_in("infron-llm")
        self.assertTrue(bodies[base + "/chat/completions"]["messages"])
        self.assertTrue(bodies[base + "/embeddings"]["input"])
        rerank = bodies[base + "/rerank"]
        self.assertTrue(rerank["query"])
        self.assertTrue(0 < rerank["top_n"] <= len(rerank["documents"]))
        job = bodies[base + "/batch"]
        self.assertTrue(job["model"])
        self.assertNotIn("provider", job)
        rows = job["requests"]
        self.assertTrue(rows)
        self.assertEqual(len({row["custom_id"] for row in rows}), len(rows))
        for row in rows:
            self.assertTrue(row["body"]["messages"])
            self.assertNotIn("provider", row["body"])

    def test_speech_and_media_requests(self):
        bodies = requests_in("infron-media")
        for kind in ("images", "videos"):
            body = bodies[f"https://media.onerouter.pro/v1/{kind}/generations"]
            self.assertTrue(body["prompt"])
            self.assertTrue(body["model"])
        speech = bodies["https://llm.onerouter.pro/v1/audio/speech"]
        self.assertTrue(speech["input"] and speech["voice"])
        self.assertNotIn("prompt", speech)

    def test_tavily_requests(self):
        bodies = requests_in("infron-search")
        base = "https://search.onerouter.pro/v1/tavily"
        self.assertTrue(bodies[base + "/search"]["query"])
        urls = bodies[base + "/extract"]["urls"]
        self.assertIsInstance(urls, list)
        self.assertTrue(urls and all(url.startswith("https://") for url in urls))
