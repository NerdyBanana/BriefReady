"""Regressions from exploratory judge-style inputs; not a blind accuracy benchmark."""
import pytest
from fastapi.testclient import TestClient
from app import app, build_analysis, rule_extract

client = TestClient(app)


def compare(original, change):
    baseline = build_analysis(original)['requirements']
    response = client.post('/api/compare', json={'baseline': baseline, 'text': change, 'use_ai': False})
    assert response.status_code == 200
    return response.json()['changes']


@pytest.mark.parametrize('text', [
    'Do not add payment gateway.', "Don't build customer login.",
    'Never offer online payments.', 'Customers must not be able to pay by credit card.',
])
def test_negative_requests_cannot_become_positive_deliverables(text):
    rows = rule_extract(text)
    assert rows and all(row['excluded'] for row in rows)
    changes = compare('Build a website.', text)
    assert all(row['classification'] == 'Unclear' for row in changes)
    assert all(row['operation'] == 'none' for row in changes)


@pytest.mark.parametrize('text', [
    'There are no problems with login.', 'Do not remove customer login.',
    'Not only login but shopping cart is required.',
])
def test_preservation_and_not_only_do_not_exclude_features(text):
    assert all(not row['excluded'] for row in rule_extract(text))


@pytest.mark.parametrize('text,key', [
    ('Members should sign into their accounts.', 'auth'),
    ('Customers should pay by credit card.', 'payment'),
    ('Customers pay by debit card.', 'payment'),
    ('Build a twelve-page website.', 'pages'),
    ('Create twenty-one pages.', 'pages'),
])
def test_grounded_additional_domain_phrasings(text, key):
    result = build_analysis(text)
    row = next(r for r in result['requirements'] if r['key'] == key)
    assert row['status'] == 'Confirmed'
    assert row['quote'] in text and not row['excluded']
    assert all(text[s['start']:s['end']] == s['quote'] for s in row['spans'])


@pytest.mark.parametrize('change,after,basis', [
    ('Increase to twelve pages.', 12, 'explicit total'),
    ('Add three pages.', 8, 'additional pages'),
    ('We need three more pages.', 8, 'additional pages'),
    ('Change from five pages to ten pages.', 10, 'explicit total'),
])
def test_explicit_page_growth_is_expansion_without_automatic_billing(change, after, basis):
    rows = compare('Build a five-page website.', change)
    pages = next(r for r in rows if r['key'] == 'pages')
    assert pages['classification'] == 'Scope expansion'
    assert pages['quantity_delta'] == dict(unit='pages', before=5, after=after, change=after-5, basis=basis)
    assert pages['baseline_evidence'] and pages['quote'] in change
    assert 'price' not in pages and 'amount' not in pages


def test_page_reduction_remains_nonbillable_and_uncertain_counts_are_not_guessed():
    row = next(r for r in compare('Build five pages.', 'Reduce to three pages.') if r['key'] == 'pages')
    assert row['classification'] == 'Potential revision'
    assert row['quantity_delta']['change'] == -2
    for text in ['We might need eight pages.', 'Build about eight pages.', 'Build five or eight pages.']:
        row = next(r for r in compare('Build five pages.', text) if r['key'] == 'pages')
        assert row['classification'] != 'Scope expansion'
        assert row['quantity_delta'] is None


def test_custom_wording_is_only_a_review_candidate_never_an_automatic_match():
    baseline = build_analysis('Export monthly sales reports as CSV.')['requirements']
    baseline[0]['status'] = 'Confirmed'
    result = client.post('/api/compare', json={'baseline': baseline,
        'text': 'Download monthly sales reports as CSV.', 'use_ai': False}).json()['changes'][0]
    assert result['classification'] == 'Unclear' and result['match_method'] == 'unmatched'
    assert result['key'] != baseline[0]['key'] and result['baseline_evidence'] == []
    candidate = result['match_candidates'][0]
    assert candidate['key'] == baseline[0]['key'] and 'csv' in candidate['shared_terms']
    assert candidate['evidence'] == baseline[0]['evidence']
    unrelated = client.post('/api/compare', json={'baseline': baseline,
        'text': 'Create a music player.', 'use_ai': False}).json()['changes'][0]
    assert unrelated['match_candidates'] == []


def test_fault_phrasing_stays_a_nonbillable_defect_for_an_approved_feature():
    row = compare('Build a website with a contact form.', 'The contact form is not sending emails.')[0]
    assert row['classification'] == 'Defect correction'
    assert not row['excluded']


def test_clarification_questions_give_concrete_decisions_and_preserve_conflicts():
    result = build_analysis('Build a modern website quickly. No login. Add customer login.')
    questions = {q['key']: q['question'] for q in result['questions']}
    assert 'reference' in questions['design'] and 'approve' in questions['design']
    assert 'exact launch date' in questions['deadline']
    assert 'included or excluded' in questions['auth']
    assert any(row['key'] == 'auth' and row['status'] == 'Unclear' for row in result['requirements'])
