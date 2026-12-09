import io
import json
import urllib.error
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

import pytest
import yaml
from fastapi.testclient import TestClient

from app import app, build_analysis, rule_extract, validate_ai, gemini

client = TestClient(app)


@pytest.mark.parametrize('text,excluded', [
    ('No login or shopping cart.', {'auth', 'cart'}),
    ('Login and shopping cart are not included.', {'auth', 'cart'}),
    ("We do not need login or cart.", {'auth', 'cart'}),
    ('A website without login.', {'auth'}),
    ('No login, but shopping cart is required.', {'auth'}),
])
def test_coordinated_exclusions(text, excluded):
    rows = rule_extract(text)
    assert {r['key'] for r in rows if r['excluded']} == excluded


def test_newlines_consolidation_and_evidence():
    text = 'Build a website\nAdd a contact form\nThe homepage colour should be black\nThe website needs a contact form'
    result = build_analysis(text)
    assert {r['key'] for r in result['requirements']} >= {'website', 'contact', 'design'}
    for key in ('website', 'contact', 'design'):
        assert len([r for r in result['requirements'] if r['key'] == key]) == 1
    for row in result['requirements']:
        assert all(q in text for q in row['evidence'])
    contact = next(r for r in result['requirements'] if r['key'] == 'contact')
    assert len(contact['evidence']) == 2
    assert contact['quote'] == 'contact form'
    assert len(contact['quote']) < len(contact['evidence'][0])


def test_conflict_is_unresolved_and_high_priority():
    result = build_analysis('No login. Add customer login. Build a modern website.')
    assert all(r['status'] == 'Unclear' for r in result['requirements'] if r['key'] == 'auth')
    q = {r['key']: r for r in result['questions']}
    assert q['auth']['priority'] >= 98
    assert q['budget']['priority'] > q['design']['priority']
    assert q['deadline']['priority'] > q['design']['priority']


def test_stable_unknown_keys():
    a = rule_extract('Please add analytics')[0]
    b = rule_extract('Please add translations')[0]
    assert a['key'] != b['key']
    assert a['key'] == rule_extract('Please add analytics')[0]['key']


def test_interpretations_do_not_override_exclusions():
    result = build_analysis('Build a website and product catalogue. Online purchasing is not included.')
    assert not result['interpretations']
    assert not any(r['key'] == 'payment' for r in result['requirements'])
    result = build_analysis('Build a product catalogue with a booking system.')
    assert len(result['interpretations']) == 4
    assert all('features' in i and 'decisions' in i for i in result['interpretations'])


def test_graph_integrity():
    result = build_analysis('Build a website with online ordering and payment gateway.')
    ids = [n['id'] for n in result['graph']['nodes']]
    assert len(ids) == len(set(ids))
    assert all(e['source'] in ids and e['target'] in ids for e in result['graph']['edges'])
    assert {q['key'] for q in result['questions']} >= {'budget', 'deadline', 'fulfilment', 'payment_provider'}


@pytest.mark.parametrize('bad', [
    {'key': [], 'title': 'Login', 'quote': 'website', 'status': 'Confirmed'},
    {'key': 'auth', 'title': 'Login', 'quote': 'website', 'status': 'Confirmed'},
    {'key': 'auth', 'title': '', 'quote': 'login', 'status': 'Confirmed'},
    {'key': 'auth', 'title': 'Login', 'quote': 'fabricated', 'status': 'Confirmed'},
])
def test_invalid_ai_grounding(bad):
    assert validate_ai({'requirements': [bad]}, 'website login') == []


def test_ai_cannot_reverse_exclusion():
    rows = validate_ai({'requirements': [{'key': 'auth', 'title': 'Login', 'quote': 'No login', 'status': 'Confirmed', 'excluded': False}]}, 'No login')
    assert rows[0]['excluded']


@pytest.mark.parametrize('code,status', [(400, 'invalid_request'), (401, 'authentication_failed'), (403, 'access_denied'), (404, 'model_unavailable'), (429, 'quota_or_rate_limit'), (503, 'provider_error')])
def test_provider_error_is_visible_and_sanitized(monkeypatch, code, status):
    monkeypatch.setenv('GEMINI_API_KEY', 'test-secret-do-not-return')
    error = urllib.error.HTTPError('https://provider.invalid?key=test-secret-do-not-return', code, 'secret-body', {}, None)
    with patch('app.urllib.request.urlopen', side_effect=error):
        result = build_analysis('Build a website.', use_ai=True)
    assert result['ai']['status'] == status
    assert result['mode'] == 'Rules fallback (limited)'
    assert 'test-secret-do-not-return' not in json.dumps(result)


def test_gemini_success_and_malformed_response(monkeypatch):
    monkeypatch.setenv('GEMINI_API_KEY', 'test-key')
    payload = {'requirements': [{'key': 'website', 'title': 'Website', 'quote': 'website', 'status': 'Confirmed'}]}
    response = {'candidates': [{'content': {'parts': [{'text': json.dumps(payload)}]}}]}
    with patch('app.urllib.request.urlopen', return_value=io.BytesIO(json.dumps(response).encode())):
        result = build_analysis('Build a website', use_ai=True)
    assert result['ai']['status'] == 'success'
    assert result['ai']['accepted_requirements'] == 1
    with patch('app.urllib.request.urlopen', return_value=io.BytesIO(b'not-json')):
        assert gemini('synthetic')['status'] == 'invalid_response'
    with patch('app.urllib.request.urlopen', side_effect=TimeoutError):
        assert gemini('synthetic')['status'] == 'network_or_timeout'


def test_rate_limit_does_not_silently_claim_ai(monkeypatch):
    monkeypatch.setenv('GEMINI_API_KEY', 'test-key')
    with patch('app.gemini', return_value={'status': 'provider_error', 'data': None}):
        for _ in range(8):
            assert client.post('/api/analyze', json={'text': 'website'}).status_code == 200
        result = client.post('/api/analyze', json={'text': 'website'}).json()
    assert result['ai']['status'] == 'local_rate_limit'


def test_compare_evidence_defects_and_modifications():
    baseline = build_analysis('Build a website with contact form and black design. No login.')['requirements']
    changes = client.post('/api/compare', json={'baseline': baseline, 'text': 'Fix broken contact form and add customer login. Redesign the entire website.'}).json()['changes']
    by_key = {r['key']: r for r in changes}
    assert by_key['contact']['classification'] == 'Defect correction'
    assert by_key['auth']['classification'] == 'Scope expansion'
    assert by_key['design']['classification'] == 'Major modification'
    assert 'No login' in by_key['auth']['baseline_evidence']
    assert 'Fix broken contact form' in by_key['contact']['quote']


def test_mixed_defect_and_new_work_needs_review():
    baseline = build_analysis('Build customer login.')['requirements']
    changes = client.post('/api/compare', json={'baseline': baseline, 'text': 'Fix broken login. Add registration.'}).json()['changes']
    assert changes[0]['classification'] == 'Unclear'


def item(id='a', key='auth', amount='5000', classification='Scope expansion', selected=True):
    return dict(id=id, key=key, amount=amount, classification=classification, selected=selected)


def test_prices_rounding_discount_and_nonbillable():
    result = client.post('/api/price', json={'base': '30000', 'discount': '10', 'items': [
        item(amount='10.005'), item(id='b', key='contact', amount=9999, classification='Defect correction'),
        item(id='c', key='pages', amount=300, selected=False)]}).json()
    assert result['additional'] == '10.01'
    assert result['discount'] == '1.00'
    assert result['proposed'] == '30009.01'
    assert len(result['charges']) == 1


@pytest.mark.parametrize('items', [[item(), item()], [item(), item(id='b')]])
def test_duplicate_charge_rejected(items):
    assert client.post('/api/price', json={'base': 30000, 'items': items}).status_code == 422


@pytest.mark.parametrize('classification', ['Defect correction', 'Included revision', 'Potential revision', 'Potential scope expansion', 'Clarification', 'Unclear'])
def test_nonbillable_classes_never_charge(classification):
    result = client.post('/api/price', json={'base': 100, 'items': [item(classification=classification)]}).json()
    assert result['additional'] == '0'
    assert Decimal(result['proposed']) == 100


@pytest.mark.parametrize('body', [
    {'base': -1, 'items': []}, {'base': 1, 'discount': 101, 'items': []},
    {'base': 1, 'items': [item(amount=-1)]}, {'base': 1, 'items': [item(amount='NaN')]},
    {'base': 'Infinity', 'items': []}, {'base': 1, 'items': [{'id': 'bad'}]},
    {'base': 1, 'items': [item(selected='not-a-bool')]},
])
def test_invalid_price_input(body):
    assert client.post('/api/price', json=body).status_code == 422


@pytest.mark.parametrize('text', ['', '   ', 'x' * 10001])
def test_invalid_analysis(text):
    assert client.post('/api/analyze', json={'text': text}).status_code == 422


def test_request_limits_and_validation():
    assert client.post('/api/analyze', content='not json', headers={'Content-Type': 'application/json'}).status_code == 422
    assert client.post('/api/analyze', content='text').status_code == 415
    assert client.post('/api/analyze', json={'text': 'x' * 270000}).status_code == 413
    assert client.post('/api/compare', json={'text': 'website', 'baseline': [{'status': 'Confirmed'}]}).status_code == 422
    # Python's JSON encoder allows NaN but the API must still produce valid JSON errors.
    result = client.post('/api/price', content='{"base":NaN,"items":[]}', headers={'Content-Type': 'application/json'})
    assert result.status_code == 422


def test_security_headers_files_and_server_isolation():
    for path in ('/', '/app.js', '/graph.js', '/health'):
        response = client.get(path)
        assert response.status_code == 200
        assert response.headers['x-content-type-options'] == 'nosniff'
        assert "frame-ancestors 'none'" in response.headers['content-security-policy']
    for path in ('/.env', '/app.py', '/requirements.txt', '/.git/config', '/../app.py'):
        assert client.get(path).status_code == 404
    first = client.post('/api/analyze', json={'text': 'Build a website for PRIVATE_PROJECT_A.'}).json()
    second = TestClient(app).post('/api/analyze', json={'text': 'Add a booking system.'}).json()
    assert 'PRIVATE_PROJECT_A' not in json.dumps(second)
    assert 'set-cookie' not in client.get('/health').headers
    assert first['ai']['status'] == 'not_configured'


def test_deployment_config():
    root = Path(__file__).resolve().parents[1]
    config = yaml.safe_load((root / 'render.yaml').read_text())
    service = config['services'][0]
    assert service['plan'] == 'free' and service['healthCheckPath'] == '/health'
    assert '$PORT' in service['startCommand']
    assert any(e['key'] == 'GEMINI_API_KEY' and e.get('sync') is False for e in service['envVars'])
    assert 'YOUR_GEMINI_API_KEY' in (root / '.env.example').read_text()
    assert 'PORT:-8000' in (root / 'Dockerfile').read_text()
