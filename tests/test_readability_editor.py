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

    def multimodal_section(self):
        role = read(f'.agents/roles/{EDITOR}.md')
        return role.partition('## Multimodal explanations for wiki readers')[2].split('\n## ')[0]

    def test_multimodal_options_address_specific_difficulties(self):
        section = self.multimodal_section()
        options = {}
        for item in section.split('\n- **')[1:]:
            name, _, instruction = item.partition('.**')
            options[name] = ' '.join(instruction.split('\n\n')[0].split())

        expected = {
            'See it': r'diagram.*in text.*cause',
            'Hear it': r'dialogue.*aloud',
            'Try it': r'change one detail.*what follows',
            'Follow the logic': r'observation to conclusion.*assumption',
            'Connect it': r'familiar.*analogy stops',
            'Recognize a feeling': r'possible experience.*without assigning.*motive',
            'Use it': r'practical question or decision',
            'Check the evidence': r'source supports.*what else.*uncertain',
        }
        self.assertEqual(options.keys(), expected.keys())
        for name, requirement in expected.items():
            with self.subTest(option=name):
                self.assertRegex(options[name], requirement)

    def test_multimodal_limits_survive_optional_details(self):
        section = self.multimodal_section()
        check = ' '.join(section.lower().split())
        for requirement in (
            r'use none if the passage is clear.*never turn.*eight required sections'
            r'.*classify readers by learning style or promise better comprehension',
            r'imagine a meeting.*nobody objects.*does everyone agree.*cannot tell',
            r'invented illustration supplies no evidence',
            r'qualifications visible beside the claim and example.*details collapsed',
            r'text alone preserves.*meaning, uncertainty and sources.*en/ru/uk peers',
        ):
            with self.subTest(requirement=requirement):
                self.assertRegex(check, requirement)

    def test_first_reading_requires_explanation_transfer_and_limits(self):
        # Check the editing instructions, not any reader's comprehension.
        role = read(f'.agents/roles/{EDITOR}.md')
        section = role.partition('## Check comprehension after one reading')[2].split('\n## ')[0]
        check = ' '.join(section.lower().split())
        for requirement in (
            r'nonspecialist.*after one reading',
            r'how does it work.*evidence supports the conclusion',
            r'friend in your own words.*conditions.*certainty',
            r'fresh everyday example.*which detail.*near miss.*why',
            r'what remains unknown.*evidence.*establish',
        ):
            with self.subTest(requirement=requirement):
                self.assertRegex(check, requirement)

    def test_self_check_order_and_safeguards(self):
        role = ' '.join(read(f'.agents/roles/{EDITOR}.md').lower().split())
        self.assertRegex(
            role,
            r'without looking back.*compare the answers.*original and available sources'
            r'.*repair the first obstacle.*repeat the check in each affected language',
        )
        self.assertIn('never simulate readers or claim that comprehension has been validated', role)
        self.assertIn('keep canonical table rows intact', role)
        self.assertRegex(
            role,
            r'before applying changes to questionnaire items.*'
            r'request review by `psychometrics-methodologist`',
        )

    def test_inconclusive_example_preserves_the_measured_quantity(self):
        role = read(f'.agents/roles/{EDITOR}.md')
        example = role.partition('Suppose a study reports')[2].split('\n\n')[0]
        self.assertRegex(
            ' '.join(example.split()),
            r'difference in average waiting times.*not statistically significant'
            r'.*did not give.*enough evidence.*waited less time on average'
            r'.*average waiting times were the same in both queues'
            r'.*would turn uncertainty into proof of no effect',
        )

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
