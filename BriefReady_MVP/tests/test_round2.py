"""Commercial and evidence cases added while completing Round 2."""
import io
import json
from unittest.mock import patch

from fastapi.testclient import TestClient
from app import app, build_analysis, gemini

client = TestClient(app)


def test_source_spans_are_exact_unicode_substrings():
    text = '₹30,000: Build a modern website with a contact form. No login.'
    rows = build_analysis(text)['requirements']
    for row in rows:
        for span in row['spans']:
            assert text[span['start']:span['end']] == span['quote']
    contact = next(row for row in rows if row['key'] == 'contact')
    assert contact['quote'] == 'contact form'
    assert contact['evidence'] == ['₹30,000: Build a modern website with a contact form']
    assert next(row for row in rows if row['key'] == 'auth')['excluded']


def test_removal_is_separate_from_addition_and_stays_nonbillable():
    baseline = build_analysis('Build a website with customer login and a contact form. No shopping cart.')['requirements']
    response = client.post('/api/compare', json={'baseline': baseline,
        'text': 'Remove customer login. Add a shopping cart.', 'use_ai': False})
    assert response.status_code == 200
    rows = {row['key']: row for row in response.json()['changes']}
    assert rows['auth']['operation'] == 'remove'
    assert rows['auth']['classification'] == 'Potential revision'
    assert rows['cart']['operation'] == 'add'
    assert rows['cart']['classification'] == 'Scope expansion'
    assert all(row['reason'] for row in rows.values())


def test_unmentioned_feature_does_not_become_an_explicit_exclusion():
    baseline = build_analysis('Build a website with a contact form.')['requirements']
    result = client.post('/api/compare', json={'baseline': baseline, 'text': 'Add customer login.'}).json()
    login = next(row for row in result['changes'] if row['key'] == 'auth')
    assert login['classification'] == 'Potential scope expansion'
    assert login['baseline_evidence'] == []
    assert login['match_method'] == 'unmatched'


def test_hourly_and_fixed_quote_exact_money():
    result = client.post('/api/price', json={'base': 30000, 'discount': 10, 'items': [
        {'id': 'auth', 'key': 'auth', 'classification': 'Scope expansion', 'selected': True,
         'mode': 'hourly', 'hours': '2.5', 'rate': '1500'},
        {'id': 'cart', 'key': 'cart', 'classification': 'Scope expansion', 'selected': True,
         'amount': '4000'}]}).json()
    assert result['additional'] == '7750.00'
    assert result['discount'] == '775.00'
    assert result['proposed'] == '36975.00'
    assert result['charges'][0]['hours'] == '2.5'


def test_one_extra_revision_event_covers_multiple_features():
    items = [dict(id=key, key=key, classification='Extra revision', selected=True,
                  mode='revision', amount=1000) for key in ('contact', 'design')]
    response = client.post('/api/price', json={'base': 30000, 'items': items})
    assert response.status_code == 200
    result = response.json()
    assert result['additional'] == '1000.00'
    assert len(result['charges']) == 1
    assert result['charges'][0]['covers'] == ['contact', 'design']
    assert client.post('/api/price', json={'base': 30000, 'items': items,
        'remaining_revisions': 1}).status_code == 422


def test_hourly_work_cannot_be_unpriced_or_overflow():
    item = dict(id='a', key='a', classification='Scope expansion', selected=True, mode='hourly', hours=2)
    for changes in ({}, {'rate': 1000, 'hours': 0}, {'rate': 100000000, 'hours': 100000}):
        assert client.post('/api/price', json={'base': 0, 'items': [{**item, **changes}]}).status_code == 422


def test_local_consent_switch_never_contacts_provider(monkeypatch):
    monkeypatch.setenv('GEMINI_API_KEY', 'test-key')
    with patch('app.gemini', side_effect=AssertionError('Provider should not be contacted')):
        result = client.post('/api/analyze', json={'text': 'Build a website', 'use_ai': False}).json()
    assert result['ai']['status'] == 'not_requested'
    assert result['mode'] == 'Rules fallback (limited)'


def test_design_preserves_requested_colour_and_conflicts_stay_unclear():
    rows = build_analysis('Change the homepage colour to black.')['requirements']
    assert 'black' in next(row for row in rows if row['key'] == 'design')['detail']
    graph = build_analysis('No login. Add customer login.')['graph']
    login = next(node for node in graph['nodes'] if node['id'] == 'auth')
    assert login['conflict'] and login['status'] == 'Unclear' and not login['excluded']


def test_ai_schema_rejects_extra_or_wrong_typed_fields(monkeypatch):
    monkeypatch.setenv('GEMINI_API_KEY', 'test-key')
    bad = {'requirements': [{'key': 'website', 'title': 'Website', 'quote': 'website',
                            'status': 'Confirmed', 'secret': 'invented'}]}
    body = {'candidates': [{'content': {'parts': [{'text': json.dumps(bad)}]}}]}
    with patch('app.urllib.request.urlopen', return_value=io.BytesIO(json.dumps(body).encode())):
        assert gemini('synthetic')['status'] == 'invalid_response'
