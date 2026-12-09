import importlib.util
import json
import subprocess
import sys
import types
from pathlib import Path
from fastapi.testclient import TestClient

root = Path('BriefReady_MVP').resolve()
sys.path.insert(0, str(root))
import app as upgraded

baseline = types.ModuleType('evaluation_baseline')
baseline.__file__ = str(root / 'app.py')
sys.modules[baseline.__name__] = baseline
source = subprocess.check_output(['git', 'show', '1fdb6bf:BriefReady_MVP/app.py']).decode()
exec(compile(source, baseline.__file__, 'exec'), baseline.__dict__)

def excluded(module, text, key):
    return any(r['key'] == key and r['excluded'] for r in module.rule_extract(text))

def included(module, text, key):
    return any(r['key'] == key and not r['excluded'] for r in module.rule_extract(text))

def comparison(module, original, text, key):
    response = TestClient(module.app).post('/api/compare', json={
        'baseline': module.build_analysis(original)['requirements'], 'text': text, 'use_ai': False})
    return next((r for r in response.json()['changes'] if r['key'] == key), {})

def candidate(module):
    rows = module.build_analysis('Export monthly sales reports as CSV.')['requirements']
    rows[0]['status'] = 'Confirmed'
    result = TestClient(module.app).post('/api/compare', json={'baseline': rows,
        'text': 'Download monthly sales reports as CSV.', 'use_ai': False}).json()['changes'][0]
    return bool(result.get('match_candidates')) and result['classification'] == 'Unclear' and result['key'] != rows[0]['key']

cases = [
 ('negative_add', 'Do not add payment gateway.', lambda m: excluded(m, 'Do not add payment gateway.', 'payment')),
 ('negative_build', "Don't build customer login.", lambda m: excluded(m, "Don't build customer login.", 'auth')),
 ('negative_offer', 'Never offer online payments.', lambda m: excluded(m, 'Never offer online payments.', 'payment')),
 ('negative_card', 'Customers must not be able to pay by credit card.', lambda m: excluded(m, 'Customers must not be able to pay by credit card.', 'payment')),
 ('card_paraphrase', 'Customers should pay by credit card.', lambda m: included(m, 'Customers should pay by credit card.', 'payment')),
 ('member_paraphrase', 'Members should sign into their accounts.', lambda m: included(m, 'Members should sign into their accounts.', 'auth')),
 ('hyphenated_page_count', 'Build a five-page website.', lambda m: included(m, 'Build a five-page website.', 'pages')),
 ('additional_pages', 'Five agreed pages; add three more.', lambda m: comparison(m, 'Build five pages.', 'Add three more pages.', 'pages').get('quantity_delta', {}).get('after') == 8),
 ('larger_total', 'Five agreed pages; increase to twelve.', lambda m: comparison(m, 'Build five pages.', 'Increase to twelve pages.', 'pages').get('classification') == 'Scope expansion'),
 ('contact_fault', 'The contact form is not sending emails.', lambda m: comparison(m, 'Build a contact form.', 'The contact form is not sending emails.', 'contact').get('classification') == 'Defect correction'),
 ('reviewed_wording_candidate', 'Export / download monthly sales reports as CSV.', candidate),
 ('concrete_design_question', 'Build a modern website.', lambda m: any('reference' in q['question'] and 'approve' in q['question'] for q in m.build_analysis('Build a modern website.')['questions'] if q['key'] == 'design')),
 ('preserved_login_control', 'There are no problems with login.', lambda m: included(m, 'There are no problems with login.', 'auth')),
 ('negative_contrast_control', 'No login, but shopping cart is required.', lambda m: excluded(m, 'No login, but shopping cart is required.', 'auth') and included(m, 'No login, but shopping cart is required.', 'cart')),
]

results = []
for name, text, check in cases:
    scores = []
    for module in (baseline, upgraded):
        try:
            scores.append(bool(check(module)))
        except (KeyError, TypeError, StopIteration):
            scores.append(False)
    results.append(dict(id=name, input=text, before=scores[0], after=scores[1]))
report = dict(method='Developer-selected exploratory regressions and controls, not a blind or independent accuracy benchmark.',
              baseline_commit='1fdb6bf', total=len(results), before_passed=sum(r['before'] for r in results),
              after_passed=sum(r['after'] for r in results), cases=results)
Path('outputs').mkdir(exist_ok=True)
Path('outputs/evaluation-before-after.json').write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
assert all(r['after'] for r in results)
