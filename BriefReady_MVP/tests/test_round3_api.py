from fastapi.testclient import TestClient
from app import app, build_analysis


def test_stable_identity_metadata_is_accepted_without_commercial_effects():
    rows = build_analysis('Build a website with a contact form.')['requirements']
    for row in rows:
        row.update(rid='requirement-demo', source_id='source-demo')
    result = TestClient(app).post('/api/compare', json={'text': 'Fix broken contact form.', 'baseline': rows, 'use_ai': False})
    assert result.status_code == 200
    assert result.json()['changes'][0]['classification'] == 'Defect correction'
    assert not {'quote', 'versions', 'approved', 'price'} & result.json().keys()
