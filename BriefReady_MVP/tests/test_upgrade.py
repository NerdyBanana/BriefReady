"""Curated acceptance scenarios: subset checks, not a general NLP accuracy estimate."""
import json
from pathlib import Path
import pytest
from app import build_analysis

CASES = json.loads((Path(__file__).parent / 'fixtures/intent_scenarios.json').read_text())


@pytest.mark.parametrize('case', CASES, ids=lambda c: c['id'])
def test_curated_intent_scenario(case):
    result = build_analysis(case['text'])
    for expected in case['expected']:
        assert any(all(row.get(key) == value for key, value in expected.items()) for row in result['requirements']), case['id']
    for key in case['missing']:
        assert any(row['key'] == key and row['status'] == 'Missing' for row in result['requirements'])
    for row in result['requirements']:
        assert not row['quote'] or row['quote'] in case['text']
        if row['status'] == 'Missing':
            assert not row['quote']
