import unittest
from pathlib import Path
from string import Template
from utils.file_utils import read_lines, read_scenarios, read_incidents
from utils.prompts import render, PROMPTS
from utils.router import pick_model
from utils.config_loader import get_config

ROOT = Path(__file__).resolve().parents[1]

class StarterTests(unittest.TestCase):
    def test_data_counts(self):
        self.assertEqual(len(read_lines(ROOT/'data/sample_messages.txt')), 50)
        self.assertEqual(len(read_scenarios(ROOT/'data/scenarios.txt')), 2)
        self.assertEqual(len(read_incidents(ROOT/'data/incidents.txt')), 3)
        self.assertEqual(len(read_lines(ROOT/'data/news_feed.txt')), 30)
    def test_incident_format(self):
        rows = read_incidents(ROOT/'data/incidents.txt')
        self.assertEqual([r['ID'] for r in rows], ['1','2','3'])
        self.assertEqual(rows[-1]['Area'], 'Ragama')
    def test_prompt_registry(self):
        self.assertEqual(len(PROMPTS), 11)
        for pid in ['skeleton.v1','cot_reasoning.v1','tot_reasoning.v1','overflow_summarize.v1','json_extract.v1']:
            spec = PROMPTS[pid]
            vals = {name: 'TEST' for name in Template(spec.template).get_identifiers()}
            text, result = render(pid, **vals)
            self.assertIs(spec, result)
            self.assertNotIn('${', text)
    def test_model_routing(self):
        for provider in ['google','groq']:
            self.assertTrue(pick_model(provider, 'general'))
            self.assertEqual(pick_model(provider, 'cot'), pick_model(provider, 'tot'))
        self.assertEqual(get_config().get('providers.default'), 'groq')
