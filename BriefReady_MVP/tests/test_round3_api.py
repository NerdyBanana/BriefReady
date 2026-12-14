from fastapi.testclient import TestClient
from app import app, build_analysis
import pytest


def test_stable_identity_metadata_is_accepted_without_commercial_effects():
    rows = build_analysis('Build a website with a contact form.')['requirements']
    for row in rows:
        row.update(rid='requirement-demo', source_id='source-demo')
    result = TestClient(app).post('/api/compare', json={'text': 'Fix broken contact form.', 'baseline': rows, 'use_ai': False})
    assert result.status_code == 200
    assert result.json()['changes'][0]['classification'] == 'Defect correction'
    assert not {'quote', 'versions', 'approved', 'price'} & result.json().keys()


def test_grounded_page_quantity_is_structural_and_never_a_price():
    rows=build_analysis('Build a five-page website.')['requirements']
    pages=next(r for r in rows if r['key']=='pages')
    assert pages['quantity']==5 and 'amount' not in pages
    for text in ['Maybe build eight pages.', 'Build about eight pages.', 'Build five or eight pages.']:
        pages=next(r for r in build_analysis(text)['requirements'] if r['key']=='pages')
        assert 'quantity' not in pages or pages['status']=='Unclear'


@pytest.mark.parametrize('quantity',[-1,100001,1.25,True])
def test_invalid_structural_quantity_is_rejected(quantity):
    row=dict(key='pages',status='Confirmed',detail='5 pages',quantity=quantity)
    assert TestClient(app).post('/api/compare',json={'text':'Add one page.','use_ai':False,'baseline':[row]}).status_code==422


def test_adversarial_page_numbers_do_not_crash_or_create_unsupported_totals():
    client=TestClient(app)
    for text in ['Build '+ '9'*5000 +' pages.', 'Build 100001 pages.']:
        response=client.post('/api/analyze',json={'text':text,'use_ai':False})
        assert response.status_code==200
        assert all('quantity' not in r for r in response.json()['requirements'])
    baseline=build_analysis('Build 99999 pages.')['requirements']
    response=client.post('/api/compare',json={'text':'Add two more pages.','baseline':baseline,'use_ai':False})
    assert response.status_code==200
    assert next(r for r in response.json()['changes'] if r['key']=='pages')['quantity_delta'] is None
