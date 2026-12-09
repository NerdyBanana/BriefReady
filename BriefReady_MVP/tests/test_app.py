from fastapi.testclient import TestClient
from app import app, build_analysis, validate_ai
c=TestClient(app)
def test_health(): assert c.get('/health').json()['status']=='ok'
def test_page(): assert c.get('/').status_code==200
def test_quotes():
 t='Build a modern website with five pages and a contact form. Online purchasing is not included.'
 a=build_analysis(t)
 assert all(r['quote'] in t for r in a['requirements'] if r['quote'])
 assert any(r['key']=='orders' and r['excluded'] for r in a['requirements'])
 assert not any(r['key']=='payment' for r in a['requirements'])
 assert any(r['status']=='Missing' for r in a['requirements'])
def test_scope():
 t='Build a website with a contact form. Online payments are not included.'
 baseline=build_analysis(t)['requirements']
 r=c.post('/api/compare',json={'baseline':baseline,'text':'Add payment gateway. Fix broken contact form.'}).json()['changes']
 assert any(x['key']=='payment' and x['classification']=='Scope expansion' for x in r)
 assert any(x['key']=='contact' and x['classification']=='Defect correction' for x in r)
def test_prices():
 items=[{'id':'a','classification':'Scope expansion','selected':True,'amount':5000},{'id':'b','classification':'Scope expansion','selected':True,'amount':7000},{'id':'c','classification':'Scope expansion','selected':True,'amount':4000},{'id':'d','classification':'Defect correction','selected':True,'amount':9000}]
 assert c.post('/api/price',json={'base':30000,'items':items}).json()['proposed']=='46000.00'
def test_fake_evidence():
 assert validate_ai({'requirements':[{'quote':'fabricated','title':'Login','key':'auth','status':'Confirmed'}]},'Website')==[]
