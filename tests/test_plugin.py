"""Ensure marketplace installation and both Codex manifest formats agree."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PluginTest(unittest.TestCase):
    def test_marketplace(self):
        market = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        entry, = market["plugins"]
        self.assertEqual(f"{entry['name']}@{market['name']}", "infron@infron")
        self.assertEqual(entry["source"]["source"], "local")
        plugin = ROOT / entry["source"]["path"]
        portable = json.loads((plugin / "plugin.json").read_text())
        overlay = json.loads((plugin / ".codex-plugin/plugin.json").read_text())
        self.assertEqual(portable["name"], entry["name"])
        for key in portable.keys() - {"$schema"}:
            self.assertEqual(overlay[key], portable[key], key)
        self.assertEqual(plugin / overlay["skills"], plugin / "skills")
        self.assertTrue((plugin / overlay["onboardingSkill"]).is_file())
        self.assertIn(portable["version"], (ROOT / "README.md").read_text())
