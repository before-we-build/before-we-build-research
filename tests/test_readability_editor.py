"""Integration checks for the editor shared by both agent generators."""

import hashlib
import json
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EDITOR = 'readability-editor'


def read(path):
    # Match Git's LF representation on Windows checkouts as well.
    return (ROOT / path).read_text(encoding='utf-8')


class ReadabilityEditorTests(unittest.TestCase):
    def test_routing_and_access(self):
        registry = json.loads(read('.agents/registry.json'))
        role = registry['roles'][EDITOR]
        self.assertEqual(role['reports_to'], registry['entrypoint'])
        self.assertEqual(role['access'], 'write')
        self.assertIn(EDITOR, read(f".agents/roles/{registry['entrypoint']}.md"))
        config = tomllib.loads(read(f'.codex/agents/{EDITOR}.toml'))
        self.assertEqual(config['name'], EDITOR)
        self.assertEqual(config['description'], role['description'])
        self.assertEqual(config['sandbox_mode'], 'workspace-write')

    def test_both_generators_share_one_instruction(self):
        canonical = read(f'.agents/roles/{EDITOR}.md').strip()
        self.assertTrue(canonical)
        config = tomllib.loads(read(f'.codex/agents/{EDITOR}.toml'))
        self.assertTrue(config['developer_instructions'].strip().endswith(canonical))
        for host in ('.opencode', '.claude', '.agents'):
            with self.subTest(host=host):
                adapter = read(f'{host}/agents/{EDITOR}.md')
                self.assertTrue(adapter.strip().endswith(canonical))

    def test_portable_deployment_lock(self):
        lock = json.loads(read('deployments/agent-system.lock.json'))
        paths = {
            f'governance/agent-system/roles/{EDITOR}.yaml': 'canonical_sources',
            f'.agents/agents/{EDITOR}.md': 'projections',
            f'.claude/agents/{EDITOR}.md': 'projections',
        }
        for path, section in paths.items():
            with self.subTest(path=path):
                digest = hashlib.sha256(read(path).encode('utf-8')).hexdigest()
                self.assertEqual(lock[section][path], digest)
